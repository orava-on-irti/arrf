#!/usr/bin/env python3
"""The Director's check.

Reads the Director's board and the project, and changes nothing. It names what
is off, one line for each finding, and ends with exit code 1 when it found
something and 0 when it found nothing.

    python tools/check.py [--root <project>] [--director .director]
                          [--reports reports] [--cap 100]
                          [--version-home VERSION]

On the board (Design/directors-board.md, "The check"):
    size       the state is over its cap, or a journal entry written since the
               last report is over 8 lines
    stale      a line of work was last checked before the last report
    unlisted   a branch is not merged and the board does not name it
    silence    the state has not changed for a day while commits were made
    inbox      the inbox holds lines that were not read

On the `changes` key (Design/records-and-live-state.md, "Who keeps the key"):
    frozen     a `frozen` file changed, or a file left a `frozen` folder
    append     a line above the end of an `append` or `rolling` file changed or
               went missing, and it is not in the file's archive
    loosened   a value became looser and no journal entry tagged `Ruling`
               names the file
    unguarded  a `live` file has no earlier versions
    value      the key holds a word that is not one of the four

On the version number (the sheet's standing answer on version numbers):
    version    a `.md` file under version control says in its frontmatter key
               `version` another number than the project's, which stands in
               `VERSION` unless the check is told another file; or a home
               that the check was told is not there
Where no home stands, a note names the `.md` files that say a version. The
check reads nothing else about version numbers.

What the check cannot see. It compares a record with the version control that
tracks it, from the commit in which the file took its value, and a line is
held from the commit that first holds it. A line that no commit holds yet is
not held: a change to it leaves no trace. A record outside version control is
not compared. A file whose key was taken out altogether is no longer found. Whether a line of work's state is true is the Director's own
reading and is not checked here.

Only the standard library and `git` are used.
"""
import argparse
import datetime as dt
import io
import math
import os
import re
import subprocess
import sys

RANK = {"live": 0, "rolling": 1, "append": 2, "frozen": 3}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv"}
ENTRY = re.compile(r"^- (\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2})")
STAMP = re.compile(r"(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2})")
REPORT = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-(\d{2})(\d{2})-.*\.md$")
FOLDER_LINE = re.compile(r"^Changes in this folder:\s*`?([A-Za-z]+)`?\s*\.?\s*$", re.I | re.M)
ENTRY_CAP = 8
STATE_CAP = 100


# ---------------------------------------------------------------- reading

def read(path):
    with io.open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def split_front(text):
    """Return the frontmatter's keys and the body below it."""
    text = text.lstrip("\ufeff")
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            keys = {}
            for line in lines[1:i]:
                m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
                if m:
                    keys[m.group(1)] = m.group(2).strip().strip("'\"")
            return keys, "\n".join(lines[i + 1:])
    return {}, text


def own_value(text):
    return split_front(text)[0].get("changes")


def folder_value(text):
    m = FOLDER_LINE.search(split_front(text)[1])
    return m.group(1).lower() if m else None


def count(text):
    """Count lines as a report is counted: a heading is one line; a list item,
    a table row and a paragraph are one line for about every 100 characters;
    blank lines, comments and a table's rule are not counted."""
    n = 0
    for line in text.splitlines():
        t = line.strip()
        if not t or set(t) <= set("|-: ") or t.startswith("<!--"):
            continue
        n += 1 if t.startswith("#") else max(1, math.ceil(len(t) / 100))
    return n


def body_lines(text):
    return [line.rstrip() for line in split_front(text)[1].split("\n") if line.strip()]


def short(line, n=60):
    line = line.strip()
    return line if len(line) <= n else line[:n - 3] + "..."


# ---------------------------------------------------------------- git

def git(cwd, *args):
    try:
        r = subprocess.run(["git", "-C", cwd] + list(args), capture_output=True)
    except OSError:
        return 1, ""
    return r.returncode, r.stdout.decode("utf-8", "replace")


class Repos:
    """Finds the repository that tracks a file. A folder with a repository of
    its own inside the project is read from that repository."""

    def __init__(self):
        self._top, self._tracked, self._history = {}, {}, {}

    def of(self, path):
        d = os.path.dirname(path)
        if d not in self._top:
            rc, out = git(d, "rev-parse", "--show-toplevel")
            self._top[d] = os.path.realpath(out.strip()) if rc == 0 and out.strip() else None
        return self._top[d]

    def rel(self, top, path):
        return os.path.relpath(os.path.realpath(path), top).replace(os.sep, "/")

    def tracked(self, path):
        top = self.of(path)
        if not top:
            return False
        if top not in self._tracked:
            rc, out = git(top, "ls-files", "-z")
            self._tracked[top] = set(out.split("\0")) if rc == 0 else set()
        return self.rel(top, path) in self._tracked[top]

    def history(self, path):
        """The commits that changed the file, the newest first."""
        if path not in self._history:
            top = self.of(path)
            rc, out = git(top, "log", "--format=%H", "--", self.rel(top, path)) if top else (1, "")
            self._history[path] = out.split() if rc == 0 else []
        return self._history[path]

    def show(self, top, commit, rel):
        rc, out = git(top, "show", "%s:%s" % (commit, rel))
        return out if rc == 0 else None

    def run_start(self, source, value, getval):
        """The oldest commit of the unbroken run in which `source` holds
        `value`, counted back from the newest commit. None when the newest
        commit does not hold it."""
        top = self.of(source)
        if not top:
            return None
        rel, start = self.rel(top, source), None
        for commit in self.history(source):
            text = self.show(top, commit, rel)
            if text is None or getval(text) != value:
                break
            start = commit
        return start


# ---------------------------------------------------------------- the board

def newest_report(rdir):
    best = None
    if os.path.isdir(rdir):
        for name in os.listdir(rdir):
            m = REPORT.match(name)
            if m:
                t = dt.datetime(*map(int, m.groups()))
                if best is None or t > best[0]:
                    best = (t, name)
    return best


def table_under(body, heading):
    """The first table under a heading, as a header and its rows."""
    lines = body.split("\n")
    start = next((i for i, l in enumerate(lines) if l.strip().lower() == heading.lower()), None)
    if start is None:
        return None, []
    rows = []
    for line in lines[start + 1:]:
        t = line.strip()
        if t.startswith("## "):
            break
        if t.startswith("|"):
            rows.append([c.strip() for c in t.strip("|").split("|")])
        elif rows and t and not t.startswith("<!--"):
            break
    if not rows:
        return None, []
    return rows[0], [r for r in rows[1:] if not set("".join(r)) <= set("-: ")]


def check_board(root, ddir, rdir, cap, now, add, note):
    board = os.path.join(ddir, "board.md")
    if not os.path.isfile(board):
        note("no board at %s; the board is not checked" % os.path.relpath(board, root))
        return
    text = read(board)
    keys, body = split_front(text)
    if cap is None:
        cap = int(keys["cap"]) if keys.get("cap", "").isdigit() else STATE_CAP
    lines = count(body)
    note("state: %d of %d lines" % (lines, cap))
    if lines > cap:
        add("size", "board.md", "the state has %d lines, its cap is %d" % (lines, cap))

    report = newest_report(rdir)
    note("newest report: %s" % (report[1] if report else "none"))

    jdir = os.path.join(ddir, "journal")
    if os.path.isdir(jdir):
        for name in sorted(os.listdir(jdir)):
            if not name.endswith(".md"):
                continue
            for line in read(os.path.join(jdir, name)).split("\n"):
                m = ENTRY.match(line)
                if not m:
                    continue
                when = dt.datetime(*map(int, m.groups()))
                size = math.ceil(len(line.strip()) / 100)
                if size > ENTRY_CAP and (report is None or when > report[0]):
                    add("size", "journal/" + name,
                        "the entry of %s has %d lines, the cap is %d" % (when.strftime("%Y-%m-%d %H:%M"), size, ENTRY_CAP))

    header, rows = table_under(body, "## Lines of work")
    if header is None:
        note("no table under \"Lines of work\"; its rows are not checked")
    else:
        col = next((i for i, h in enumerate(header) if h.lower() == "checked"), None)
        for row in rows:
            name = row[0] if row else "?"
            cell = row[col] if col is not None and col < len(row) else ""
            m = STAMP.search(cell)
            if "told, not checked" in cell.lower():
                add("stale", "board.md", "\"%s\" is told, not checked" % name)
            elif not m:
                add("stale", "board.md", "\"%s\" has no time under \"Checked\"" % name)
            elif report and dt.datetime(*map(int, m.groups())) < report[0]:
                add("stale", "board.md", "\"%s\" was last checked %s, before the last report" % (name, m.group(0)))

    rc, out = git(root, "branch", "--format=%(refname:short)", "--no-merged", "HEAD")
    if rc == 0:
        for branch in out.split():
            if branch not in body:
                add("unlisted", branch, "the branch is not merged and the board does not name it")

    age = now - dt.datetime.fromtimestamp(os.path.getmtime(board))
    if age > dt.timedelta(hours=24):
        rc, out = git(root, "log", "--all", "--since=24 hours ago", "--format=%H", "-1")
        if rc == 0 and out.strip():
            add("silence", "board.md", "the state has not changed for %d hours while commits were made" % (age.total_seconds() // 3600))

    inbox = os.path.join(ddir, "inbox.md")
    if os.path.isfile(inbox):
        waiting = [l for l in split_front(read(inbox))[1].split("\n") if l.lstrip().startswith("- ")]
        if waiting:
            add("inbox", "inbox.md", "%d lines wait to be read" % len(waiting))


# ---------------------------------------------------------------- the key

FRAMEWORK = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))


def walk(root, framework=None):
    """Yield the project's files. The framework's own folder is not the project's
    where it stands inside the project, f.ex. as a skill's folder."""
    own = os.path.normcase(os.path.realpath(framework or FRAMEWORK))
    if own == os.path.normcase(os.path.realpath(root)):
        own = None
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS
                   and not (d == "worktrees" and os.path.basename(folder) == ".claude")
                   and os.path.normcase(os.path.realpath(os.path.join(folder, d))) != own]
        for name in files:
            yield os.path.join(folder, name)


def compare(value, base, work, archive_lines):
    """None when the record stands as it was, else what changed."""
    old, new = body_lines(base), body_lines(work)
    # One line may stand at a record's start: that it is replaced or corrected.
    for cand in (new, new[1:]):
        if value == "frozen" and cand == old:
            return None
        if value == "append" and cand[:len(old)] == old:
            return None
        if value == "rolling":
            have = set(cand)
            lost = [l for l in old if l not in have and l not in archive_lines]
            kept = [l for l in old if l in have]
            it = iter(cand)
            if not lost and all(l in it for l in kept):
                return None
    if value == "rolling":
        have = set(new)
        lost = [l for l in old if l not in have and l not in archive_lines]
        if lost:
            return "%d lines are in neither the file nor its archive, the first: \"%s\"" % (len(lost), short(lost[0]))
        return "the lines that stayed are no longer in their order"
    for i, line in enumerate(old):
        if i >= len(new) or new[i] != line:
            return "line %d of %d changed or went missing: \"%s\"" % (i + 1, len(old), short(line))
    return "%d lines were added to it" % (len(new) - len(old))


def archive_of(path, keys):
    target = keys.get("archive")
    if not target:
        return set()
    target = os.path.join(os.path.dirname(path), target)
    files = [target] if os.path.isfile(target) else list(walk(target)) if os.path.isdir(target) else []
    lines = set()
    for f in files:
        lines.update(l.rstrip() for l in read(f).split("\n") if l.strip())
    return lines


def journal_rulings(ddir):
    jdir, out = os.path.join(ddir, "journal"), []
    if os.path.isdir(jdir):
        for name in os.listdir(jdir):
            if name.endswith(".md"):
                out += [l for l in read(os.path.join(jdir, name)).split("\n") if "Ruling" in l]
    return out


def check_keys(root, ddir, add, note):
    repos = Repos()
    files = list(walk(root))
    own, folders = {}, {}
    for path in files:
        if not path.lower().endswith(".md"):
            continue
        try:
            text = read(path)
        except OSError:
            continue
        value = own_value(text)
        if value is not None:
            own[path] = value.lower()
        if os.path.basename(path).lower() == "index.md":
            fv = folder_value(text)
            if fv:
                folders[os.path.dirname(path)] = (fv, path)

    def where(path):
        return os.path.relpath(path, root).replace(os.sep, "/")

    def folder_rule(path):
        d = os.path.dirname(path)
        while len(d) >= len(root):
            if d in folders:
                return folders[d]
            parent = os.path.dirname(d)
            if parent == d:
                break
            d = parent
        return None

    rulings = None
    guarded = 0
    for path in files:
        source, value, getval = path, own.get(path), own_value
        if value is None:
            rule = folder_rule(path)
            if rule is None or rule[1] == path:
                continue
            value, source, getval = rule[0], rule[1], folder_value
        if value not in RANK:
            add("value", where(source), "\"%s\" is not one of frozen, append, rolling, live" % value)
            continue

        if source == path:
            # Did the value become looser along the file's history?
            top = repos.of(path)
            seen = []
            if top:
                rel = repos.rel(top, path)
                for commit in reversed(repos.history(path)):
                    text = repos.show(top, commit, rel)
                    seen.append(own_value(text) if text is not None else None)
            seen.append(value)
            for before, after in zip(seen, seen[1:]):
                if before in RANK and RANK.get(after or "live", 0) < RANK[before]:
                    if rulings is None:
                        rulings = journal_rulings(ddir)
                    if not any(os.path.basename(path) in line for line in rulings):
                        add("loosened", where(path),
                            "the value went from %s to %s and no journal entry tagged Ruling names the file" % (before, after or "no key"))
                    break

        if value == "live":
            if source == path and not repos.tracked(path):
                add("unguarded", where(path), "the file is live and no version control keeps its earlier versions")
            continue

        top = repos.of(source)
        if not top or repos.of(path) != top or not repos.tracked(path):
            continue
        start = repos.run_start(source, value, getval)
        if start is None:
            continue
        rel = repos.rel(top, path)
        base_commit, base = start, repos.show(top, start, rel)
        if base is None:
            history = repos.history(path)
            base_commit = history[-1] if history else None
            base = repos.show(top, base_commit, rel) if base_commit else None
        if base is None:
            continue
        guarded += 1
        keys = split_front(read(path))[0] if source == path else {}
        archive = archive_of(path, keys) if value == "rolling" else set()
        # A line is held from the commit that first holds it. A later commit
        # that keeps the record becomes the new ground. One that breaks it is
        # passed over, so a record that was put right again is not named.
        rc, out = git(top, "log", "--reverse", "--format=%H", "%s..HEAD" % base_commit, "--", rel)
        for commit in (out.split() if rc == 0 else []):
            text = repos.show(top, commit, rel)
            if text is not None and compare(value, base, text, archive) is None:
                base = text
        what = compare(value, base, read(path), archive)
        if what:
            add("frozen" if value == "frozen" else "append", where(path), what)

    # A file that left a folder of records.
    for folder, (value, index) in folders.items():
        if value not in ("frozen", "append"):
            continue
        top = repos.of(index)
        start = repos.run_start(index, value, folder_value) if top else None
        if start is None:
            continue
        rc, out = git(top, "ls-tree", "-r", "--name-only", "-z", start, "--", repos.rel(top, folder) + "/")
        for rel in (out.split("\0") if rc == 0 else []):
            if rel and not os.path.exists(os.path.join(top, rel)):
                add("frozen", rel, "the file left a folder whose records are %s" % value)

    note("records held against version control: %d" % guarded)


# ---------------------------------------------------------------- running

def check_version(root, add, note, name=None):
    """Name a file that says a version of its own."""
    told, name = name is not None, (name or "VERSION").replace("\\", "/")
    home = os.path.join(root, name)
    number = read(home).strip() if os.path.isfile(home) else None
    if number is None and told:
        add("version", name, "the home that the check was told is not there")
        return
    code, out = git(root, "ls-files", "-z")
    said = []
    for rel in ([n for n in out.split("\0") if n] if code == 0 else []):
        if not rel.lower().endswith(".md") or rel == name:
            continue
        try:
            value = split_front(read(os.path.join(root, rel)))[0].get("version")
        except (OSError, ValueError):
            continue
        if value is not None:
            said.append((rel, str(value).strip()))
    if number is None:
        note("version: no home" + ("; a version is said in " + ", ".join(r for r, _ in said) if said else ""))
        return
    note("version: %s" % (short(number) or "empty"))
    for rel, value in said:
        if value.lstrip("v") != number:
            add("version", rel, "the file says %s and `%s` says %s" % (short(value), name, short(number)))


def run(root, director=".director", reports="reports", cap=None, now=None, version=None):
    """Return the notes and the findings. A finding is (kind, where, what)."""
    root = os.path.realpath(root)
    ddir = os.path.join(root, director)
    notes, findings = [], []
    now = now or dt.datetime.now()
    check_board(root, ddir, os.path.join(root, reports), cap, now,
                lambda *f: findings.append(f), notes.append)
    check_keys(root, ddir, lambda *f: findings.append(f), notes.append)
    check_version(root, lambda *f: findings.append(f), notes.append, version)
    return notes, findings


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".", help="the project's main checkout")
    p.add_argument("--director", default=".director", help="the Director's folder, under the root")
    p.add_argument("--reports", default="reports", help="the home of the reports, under the root")
    p.add_argument("--cap", type=int, default=None, help="the state's cap in lines; else the board's key `cap`, else 100")
    p.add_argument("--version-home", default=None, help="the file that holds the version number and nothing else, under the root; else `VERSION`")
    a = p.parse_args(argv)
    now = dt.datetime.now()
    notes, findings = run(a.root, a.director, a.reports, a.cap, now, a.version_home)
    out = ["The Director's check, %s, %s" % (now.strftime("%Y-%m-%d %H:%M"), os.path.realpath(a.root))]
    out += ["  " + n for n in notes]
    out += ["%-9s %s: %s" % f for f in findings]
    out.append("Nothing found." if not findings else "%d found." % len(findings))
    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8", "replace"))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())

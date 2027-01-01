#!/usr/bin/env python3
"""The Director's check.

Reads the Director's board and the project, and changes nothing. It names what
is off, one line for each finding, and ends with exit code 1 when it found
something and 0 when it found nothing.

    python tools/check.py [--root <project>] [--folder .arrf]
                          [--reports <folder>/reports] [--cap 100]
                          [--version-home VERSION]

On the framework's folder:
    old        an older home still stands (Design/moving-into-arrf.md), and the
               sheet does not name `.director/` as a folder that stays

On the board (Design/directors-board.md, "The check"):
    size       the state is over its cap, or a journal entry written since the
               last report is over 8 lines
    stale      a line of work was last checked before the last report
    unlisted   a branch is not merged, the board does not name it, and the sheet does
               not name it in backticks as one that stays. A branch that a named
               one holds whole is left out
    silence    the state has not changed for a day while commits were made
    inbox      the inbox holds lines that were not read

On the `changes` key (Design/records-and-live-state.md, "Who keeps the key"):
    frozen     a `frozen` file changed, or a file left a `frozen` folder
    append     a line above the end of an `append` or `rolling` file changed or
               went missing, and it is not in the file's archive. With the key
               `newest: first` new entries go on top: a line below changed
    loosened   a value became looser and no journal entry tagged `Ruling`
               names the file
    unguarded  a `live` file has no earlier versions
    value      the key holds a word that is not one of the four

On git itself:
    unread     a repository is there and git did not answer a question about
               it: it failed, it is not installed, or this branch has no
               commit yet while others have. What hangs on the answer is not
               checked, and "Nothing found." is never said then

On the version number (the sheet's standing answer on version numbers):
    version    a `.md` file under version control says in its frontmatter key
               `version` another number than the project's, which stands in
               `VERSION` unless the check is told another file; or a home
               that the check was told is not there
Where no home stands, a note names the `.md` files that say a version.

What the check cannot see. It compares a record with the version control that
tracks it, from the commit in which the file took its value, and a line is
held from the commit that first holds it. A line that no commit holds yet is
not held: a change to it leaves no trace. A record outside version control is
not compared. A file whose key was taken out altogether is no longer found.
In a shallow clone, as build services make them, a change made before the
history begins leaves no trace; a note says that the history is cut short.

Each file is held against the repository that it stands in, so the check may
be run from a git hook. For that it does not follow `GIT_DIR`, `GIT_WORK_TREE`
and the like, which git hands to a hook. A project whose repository is kept
elsewhere and is found only through them is not compared, and a note says so.

Only the standard library and `git` are used. Where there is no version
control, a note says so and no record is compared.
"""
import argparse
import contextlib
import datetime as dt
import heapq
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
FOLDER = ".arrf"
ENTRY_CAP = 8
STATE_CAP = 100


# ---- reading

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


# ---- git

# Git hands these to a hook, and each binds every question to the one
# repository that the hook belongs to.
BINDING = {"GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY", "GIT_SHALLOW_FILE"}
PATTERNS = {"GIT_GLOB_PATHSPECS", "GIT_NOGLOB_PATHSPECS", "GIT_ICASE_PATHSPECS"}


def surroundings():
    """The environment for git: each question goes to the repository of the
    folder that it is asked in, and each path is a name and no pattern."""
    return dict({k: v for k, v in os.environ.items() if k.upper() not in BINDING | PATTERNS}, GIT_LITERAL_PATHSPECS="1")


def git_bytes(cwd, *args, stdin=None):
    """What git ended with, what it said, and the first line of its complaint."""
    try:
        r = subprocess.run(["git", "-C", cwd] + list(args), input=stdin, capture_output=True, env=surroundings())
    except OSError as e:
        return 1, b"", "git did not start: %s" % e
    return r.returncode, r.stdout, r.stderr.decode("utf-8", "replace").strip().split("\n")[0]


def git(cwd, *args):
    rc, out, _ = git_bytes(cwd, *args)
    return rc, out.decode("utf-8", "replace")


def unborn(cwd):
    """Whether nothing was committed yet, and git is right to know no history:
    no branch has a commit, and none is remembered, as it is of a lost one."""
    log = git(cwd, "rev-parse", "--git-path", "logs/HEAD")[1].strip()
    return git_bytes(cwd, "for-each-ref", "--count=1") == (0, b"", "") and not os.path.exists(os.path.join(cwd, log or "."))


def is_repository(d):
    """Whether a `.git` stands in the folder, sound or broken."""
    at = os.path.join(d, ".git")
    return os.path.isfile(at) or any(os.path.lexists(os.path.join(at, n)) for n in ("HEAD", "objects", "refs"))


def called(place, root):
    """A repository's name in what the check says."""
    if place == root:
        return "the project"
    inside = place.startswith(os.path.join(root, ""))
    return os.path.relpath(place, root).replace(os.sep, "/") if inside else place


def plain(rel):
    """Whether the name can be asked about among others: one name on a line,
    and as git writes it. A sign that does not print may break the line, and on
    a Mac git may compose the letters."""
    return rel.isprintable() and (rel.isascii() or sys.platform != "darwin")


class History:
    """A repository's commits up to HEAD, and what each did to some files. Both
    are read once, by a few calls of git, and hold for every file.

    `made` holds the files that it can speak for. What it could not read, or
    read otherwise than HEAD has it, is not there, and git is asked for that
    file alone."""

    MOST_NAMES = 32

    def __init__(self, top, rels):
        self.parents, self.first, self.date, self.head = {}, {}, {}, None
        # What a commit made of a file: its mode and content, None where it
        # took the file away. A commit that left the file alone is not there.
        self.made = {rel: {} for rel in rels if plain(rel)}
        if not self.made:
            return
        # The `--` tells git that HEAD is a commit, where a file has that name.
        rc, out = git(top, "rev-list", "--parents", "--timestamp", "HEAD", "--")
        if rc:
            if not unborn(top):
                self.made = {}
            return
        for line in out.splitlines():
            date, commit, *parents = line.split()
            self.parents[commit], self.date[commit] = parents, int(date)
            self.first[commit] = parents[0] if parents else None
            self.head = self.head or commit
        names = self._names()
        # The settings are the user's own, and each would change the answer.
        rc, out, _ = git_bytes(top, "-c", "log.diffMerges=separate", "-c", "log.follow=false", "-c", "i18n.logOutputEncoding=UTF-8",
                               "log", "--stdin", "--full-history", "-m", "--root", "--raw", "--no-abbrev", "--no-renames",
                               "--no-show-signature", "-z", "--format=%x01%H",
                               stdin=("\n".join([self.head, "--"] + names) + "\n").encode("utf-8"))
        if rc:
            self.made = {}
            return
        words, commit, folders = iter(out.split(b"\0")), None, set()
        for word in words:
            word = word.lstrip(b"\n")
            if word.startswith(b"\1"):
                commit = word[1:].decode("ascii")
            elif word.startswith(b":"):
                _, mode, _, content, what = word.split()
                rel = next(words).decode("utf-8", "replace")
                if rel in self.made:
                    self.made[rel][commit] = None if what == b"D" else (mode, content)
                above = os.path.dirname(rel)
                while above and above not in folders:
                    folders.add(above)
                    above = os.path.dirname(above)
        # A file's name that was once a folder's is left to git.
        for rel in folders & set(self.made):
            del self.made[rel]
        self._hold_against_head(top, names)

    def _names(self):
        """What git is asked to read: the files, or where they are many, the
        folders that hold them, as deep as a few names reach. Git holds each
        name against each file that it passes, so many names cost more than the
        other files of those folders do."""
        parts, depth = [rel.split("/") for rel in self.made], 1
        names = {p[0] for p in parts}
        while True:
            depth += 1
            deeper = {"/".join(p[:depth]) for p in parts}
            if deeper == names or len(deeper) > self.MOST_NAMES:
                return sorted(names)
            names = deeper

    def _hold_against_head(self, top, names):
        """Keep the files whose history ends in what HEAD holds. Whatever the
        reason was, a history that was not read is not taken for a short one."""
        rc, out, _ = git_bytes(top, "ls-tree", "-r", "-z", self.head, *(["--"] + names if len(names) <= self.MOST_NAMES else []))
        stands = {}
        for entry in out.split(b"\0")[:-1]:
            what, rel = entry.split(b"\t", 1)
            mode, _, content = what.split()
            stands[rel.decode("utf-8", "replace")] = mode, content
        self.made = {} if rc else {rel: made for rel, made in self.made.items()
                                   if self.state(rel, self.head) == stands.get(rel)}

    def state(self, rel, commit):
        """The file as it stood at the commit."""
        made = self.made[rel]
        while commit is not None and commit not in made:
            commit = self.first[commit]
        return made.get(commit)

    def same(self, rel, commit):
        """The first parent that has the file as this commit has it."""
        parents, made = self.parents[commit], self.made[rel]
        if commit not in made:
            return self.first[commit]
        if len(parents) < 2:
            return None
        return next((p for p in parents if self.state(rel, p) == made[commit]), None)

    def of(self, rel):
        """What `git log -- <file>` names: the newest first, and at a merge only
        the side that the file came from, where it came from one."""
        made, first = self.made[rel], self.first
        found, left = [], len(made)
        queue, seen, n = [(0, 0, self.head)], {self.head}, 0
        while queue and left:
            commit = heapq.heappop(queue)[2]
            # Where there is one way back, what left the file alone is passed.
            while not queue and commit not in made and first[commit] and first[commit] not in seen:
                commit = first[commit]
            left -= commit in made
            same = self.same(rel, commit)
            if same is None and commit in made:
                found.append(commit)
            for parent in [same] if same else self.parents[commit]:
                if parent not in seen:
                    seen.add(parent)
                    n += 1
                    heapq.heappush(queue, (-self.date[parent], n, parent))
        return found

    def since(self, rel, start):
        """What `git log <start>.. -- <file>` names, or None where the way back
        to `start` forks or passes it by: there git weighs the sides otherwise,
        and is asked."""
        made, first = self.made[rel], self.first
        found, commit = [], self.head
        while commit != start:
            if commit is None:
                return None
            if commit not in made:
                commit = first[commit]
                continue
            same = self.same(rel, commit)
            if same is None:
                if len(self.parents[commit]) > 1:
                    return None
                found.append(commit)
            commit = same or first[commit]
        return found


class Repos:
    """Finds the repository that tracks a file. A folder with a repository of
    its own inside the project is read from that repository.

    A call of git costs far more than its answer, so what is asked for each
    file is read once for all of `wanted`, and one running git gives the texts.
    `close` ends it.

    `failed` holds the questions that git failed at. An answer that did not
    come is never taken for one that says "nothing"."""

    def __init__(self, root):
        self.root, self.wanted, self.failed = root, [], {}
        self._top, self._tracked, self._history = {}, {}, {}
        self._rel, self._read, self._start, self._moves, self._texts = {}, {}, {}, {}, {}

    def close(self):
        for p in self._texts.values():
            self._end(p)
        self._texts = {}

    def _end(self, p):
        for pipe in (p.stdin, p.stdout):
            with contextlib.suppress(OSError):
                pipe.close()
        p.wait()

    def fail(self, place, about, complaint):
        self.failed.setdefault(place, []).append((about, complaint))

    def ask(self, place, about, *args):
        rc, out, complaint = git_bytes(place, *args)
        if rc and not unborn(place):
            self.fail(place, about, complaint)
        return "" if rc else out.decode("utf-8", "replace")

    def of(self, path):
        return self._of(os.path.dirname(path))

    def _of(self, d):
        if d not in self._top:
            above = os.path.dirname(d)
            # A folder is in the repository of the folder above it, except
            # where a repository may begin or the way leads elsewhere.
            if (d == self.root or above == d or not os.path.isdir(d) or os.path.ismount(d)
                    or any(os.path.lexists(os.path.join(d, n)) for n in (".git", "HEAD"))
                    or os.path.dirname(os.path.realpath(d)) != os.path.realpath(above)):
                rc, out, complaint = git_bytes(d, "rev-parse", "--show-toplevel")
                out = out.decode("utf-8", "replace").strip()
                self._top[d] = os.path.realpath(out) if rc == 0 and out else None
                self._look_for_a_refused(d, complaint)
            else:
                self._top[d] = self._of(above)
        return self._top[d]

    def _look_for_a_refused(self, d, complaint):
        """Where git names no repository or passes one by, and one is there."""
        if self._top[d] is None and os.path.isdir(d):
            while not is_repository(d):
                d, below = os.path.dirname(d), d
                if d == below:
                    return
            self.fail(d, "what the repository holds", complaint)
        elif self._top[d] not in (None, os.path.realpath(d)) and is_repository(d):
            home = git(d, "rev-parse", "--absolute-git-dir")[1].strip()
            if os.path.realpath(home) != os.path.realpath(os.path.join(d, ".git")):
                self.fail(d, "what the repository holds", "git passes its `.git` by and reads %s" % self._top[d])

    def rel(self, top, path):
        if (top, path) not in self._rel:
            self._rel[top, path] = os.path.relpath(os.path.realpath(path), top).replace(os.sep, "/")
        return self._rel[top, path]

    def tracked(self, path):
        top = self.of(path)
        if not top:
            return False
        if top not in self._tracked:
            self._tracked[top] = set(self.ask(top, "which files it tracks", "ls-files", "-z").split("\0"))
        return self.rel(top, path) in self._tracked[top]

    def _known(self, top, rel):
        """The repository's history, where it was read for this file."""
        if top not in self._read:
            self._read[top] = History(top, [self.rel(top, p) for p in self.wanted if self.of(p) == top])
        return self._read[top] if rel in self._read[top].made else None

    def history(self, path):
        """The commits that changed the file, the newest first."""
        if path not in self._history:
            top = self.of(path)
            rel = self.rel(top, path) if top else None
            if not top or rel.startswith("../"):
                self._history[path] = []
            elif self._known(top, rel):
                self._history[path] = self._known(top, rel).of(rel)
            else:
                self._history[path] = self.ask(top, "the history of %s" % rel, "log", "--format=%H", "--", rel).split()
        return self._history[path]

    def since(self, top, start, rel):
        """The commits after `start` that changed the file, the oldest first."""
        known = self._known(top, rel)
        found = known.since(rel, start) if known else None
        if found is None:
            return self.ask(top, "the history of %s" % rel, "log", "--reverse",
                            "--format=%H", "%s..HEAD" % start, "--", rel).split()
        return found[::-1]

    def moved_to(self, top, commit, rel):
        """Whether the commit brought the file here from another path."""
        if (top, commit) not in self._moves:
            self._moves[top, commit] = self.ask(top, "what %s moved" % commit[:10],
                                                "show", "-M", "-z", "--diff-filter=R", "--name-status", commit)
        return "\0%s\0" % rel in self._moves[top, commit]

    def show(self, top, commit, rel):
        """The file's text at the commit, None where it was not there."""
        if plain(rel):
            try:
                if top not in self._texts:
                    self._texts[top] = subprocess.Popen(["git", "-C", top, "cat-file", "--batch"], stdin=subprocess.PIPE,
                                                        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                                        env=surroundings())
                p = self._texts[top]
                p.stdin.write(("%s:%s\n" % (commit, rel)).encode("utf-8"))
                p.stdin.flush()
                head = p.stdout.readline()
                if head.endswith(b" missing\n"):
                    if not self._held(top, commit, rel):
                        return None
                else:
                    _, kind, size = head.split()
                    text = p.stdout.read(int(size) + 1)[:-1]
                    if kind == b"blob" and len(text) == int(size):
                        return text.decode("utf-8", "replace")
            except (OSError, ValueError):
                if top in self._texts:
                    self._end(self._texts.pop(top))
        rc, out, complaint = git_bytes(top, "show", "%s:%s" % (commit, rel), "--")
        if rc and self._held(top, commit, rel):
            self.fail(top, "what %s held at %s" % (rel, commit[:10]), complaint)
        return None if rc else out.decode("utf-8", "replace")

    def _held(self, top, commit, rel):
        """Whether the commit holds a file of that name, so that its text is
        there to be read. Git says "missing" of a lost text and of no file."""
        known = self._known(top, rel)
        if known and commit in known.first:
            mode = (known.state(rel, commit) or (b"",))[0].decode("ascii")
        else:
            mode = self.ask(top, "whether %s held %s" % (commit[:10], rel), "ls-tree", commit, "--", rel)[:6]
        # 160000 is another repository's commit and not a text.
        return mode not in ("", "160000")

    def run_start(self, source, value, getval):
        """The oldest commit of the unbroken run in which `source` holds
        `value`, counted back from the newest commit. None when the newest
        commit does not hold it."""
        top, asked = self.of(source), (source, value, getval)
        if not top:
            return None
        if asked not in self._start:
            rel, start = self.rel(top, source), None
            for commit in self.history(source):
                text = self.show(top, commit, rel)
                if text is None or getval(text) != value:
                    break
                start = commit
            self._start[asked] = start
        return self._start[asked]


# ---- the board

def newest_report(rdir):
    names = [n for n in os.listdir(rdir) if REPORT.match(n)] if os.path.isdir(rdir) else []
    return (dt.datetime(*map(int, REPORT.match(max(names)).groups())), max(names)) if names else None


def homes(root, folder=FOLDER, reports=None):
    """The Director's folder and the reports' home."""
    folder = os.path.join(root, folder)
    return os.path.join(folder, "roles", "director"), os.path.join(root, reports) if reports else os.path.join(folder, "reports")


def sheet_text(ddir):
    """The sheet without its comments, which speak of what a sheet may hold."""
    sheet = os.path.join(ddir, "sheet.md")
    return re.sub(r"<!--.*?-->", "", read(sheet), flags=re.S) if os.path.isfile(sheet) else ""


def check_homes(root, ddir, rdir, add):
    old = os.path.join(root, "reports")
    there = [] if os.path.normpath(rdir) == os.path.normpath(old) else [
        (os.path.join(d, n), n) for d, dirs, files in os.walk(old) for n in dirs + files]
    # A folder that the sheet names stays where it is, f.ex. as evidence.
    left = {".director/": os.path.isdir(os.path.join(root, ".director")) and "`.director/`" not in sheet_text(ddir),
            "the Director's own `.git`": os.path.exists(os.path.join(ddir, ".git")),
            # A project's own report may have such a name, and not both keys.
            "reports/": any(os.path.isfile(os.path.join(rdir, n + ".md"))
                            or REPORT.match(n) and {"kind", "changes"} <= set(split_front(read(p))[0]) for p, n in there)}
    if any(left.values()):
        add("old", ", ".join(k for k in left if left[k]), "it belongs in `.arrf/`, see Design/moving-into-arrf.md")


def journal(ddir):
    """Each line of the journal, with the name of its file."""
    jdir = os.path.join(ddir, "journal")
    names = sorted(n for n in os.listdir(jdir) if n.endswith(".md")) if os.path.isdir(jdir) else []
    return [(n, line) for n in names for line in read(os.path.join(jdir, n)).split("\n")]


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


def check_board(root, ddir, rdir, cap, now, repos, add, note):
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

    for name, line in journal(ddir):
        m = ENTRY.match(line)
        size = math.ceil(len(line.strip()) / 100)
        if m and size > ENTRY_CAP:
            when = dt.datetime(*map(int, m.groups()))
            if report is None or when > report[0]:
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

    versioned = repos.of(os.path.join(root, "a file"))
    if versioned:
        stays, about = sheet_text(ddir), "which branches are not merged"
        branches = repos.ask(root, about, "branch", "--format=%(refname:short)", "--no-merged", "HEAD").split()
        named = [b for b in branches if b in body or "`%s`" % b in stays]
        inside = set()
        if len(named) < len(branches):
            # A branch that a named one holds whole is no work of its own.
            for b in named:
                inside.update(repos.ask(root, about, "branch", "--format=%(refname:short)", "--merged", "refs/heads/" + b).split())
        for branch in branches:
            if branch not in named and branch not in inside:
                add("unlisted", branch, "the branch is not merged and the board does not name it")

    age = now - dt.datetime.fromtimestamp(os.path.getmtime(board))
    if versioned and age > dt.timedelta(hours=24):
        if repos.ask(root, "the newest commits", "log", "--all", "--since=24 hours ago", "--format=%H", "-1").strip():
            add("silence", "board.md", "the state has not changed for %d hours while commits were made" % (age.total_seconds() // 3600))

    inbox = os.path.join(ddir, "inbox.md")
    if os.path.isfile(inbox):
        waiting = [l for l in split_front(read(inbox))[1].split("\n") if l.lstrip().startswith("- ")]
        if waiting:
            add("inbox", "inbox.md", "%d lines wait to be read" % len(waiting))


# ---- the key

FRAMEWORK = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))


def walk(root, framework=None):
    """Yield the project's files. The framework's own folder is not the project's
    where it stands inside the project, f.ex. as a skill's folder."""
    own = os.path.normcase(os.path.realpath(framework or FRAMEWORK))
    if own == os.path.normcase(os.path.realpath(root)):
        own = None
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS
                   and (os.path.basename(folder), d) not in ((".claude", "worktrees"), (FOLDER, "copies"))
                   and os.path.normcase(os.path.realpath(os.path.join(folder, d))) != own]
        for name in files:
            yield os.path.join(folder, name)


TOP_ENTRY = re.compile(r"(#{2,}|[-*]|\d+\.) ")


def grew_on_top(old, new):
    """Whether one block came in above the first entry and nothing else changed."""
    first = next((i for i, line in enumerate(old) if TOP_ENTRY.match(line)), len(old))
    grown = len(new) - len(old)
    return grown >= 0 and any(new[:i] == old[:i] and new[i + grown:] == old[i:] for i in range(first + 1))


def compare(value, base, work, archive_lines, on_top=False):
    """None when the record stands as it was, else what changed."""
    old, new = body_lines(base), body_lines(work)
    # One line may stand at a record's start: that it is replaced or corrected.
    for cand in (new, new[1:]):
        if value == "frozen" and cand == old:
            return None
        if value == "append" and (grew_on_top(old, cand) if on_top else cand[:len(old)] == old):
            return None
        if value == "rolling" and all(l in cand or l in archive_lines for l in old):
            it = iter(cand)
            if all(l in it for l in old if l in cand):
                return None
    if value == "rolling":
        lost = [l for l in old if l not in new and l not in archive_lines]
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


def check_keys(root, ddir, repos, add, note):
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

    rules = {}

    def folder_rule(path):
        first = d = os.path.dirname(path)
        if first not in rules:
            while d not in folders and len(d) > len(root):
                d = os.path.dirname(d)
            rules[first] = folders.get(d)
        return rules[first]

    repos.wanted = [path for path in files if path in own or folder_rule(path)]
    guarded = 0
    kept = any(repos.of(os.path.join(d, "a file")) for d in (root, ddir))
    if not kept and not repos.failed:
        note("nothing here is under version control; no record is compared")
    if os.environ.get("GIT_DIR") and not repos.of(os.path.join(root, "a file")):
        note("GIT_DIR is set and is not followed; a record that has no repository around it is not compared")
    for top in sorted({repos.of(path) for path in repos.wanted} - {None}):
        if git(top, "rev-parse", "--is-shallow-repository")[1].strip() == "true":
            note("the history of %s is cut short (a shallow clone); a change made before the cut is not seen" % called(top, root))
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
            top, seen, gone = repos.of(path), [], False
            for commit in reversed(repos.history(path)):
                rel = repos.rel(top, path)
                text = repos.show(top, commit, rel)
                # What a move brings is not the file that left this path.
                if gone and repos.moved_to(top, commit, rel):
                    seen = []
                gone = text is None
                seen.append(None if gone else own_value(text))
            seen.append(value)
            for before, after in zip(seen, seen[1:]):
                if before in RANK and RANK.get(after or "live", 0) < RANK[before]:
                    if not any("Ruling" in line and os.path.basename(path) in line for _, line in journal(ddir)):
                        add("loosened", where(path),
                            "the value went from %s to %s and no journal entry tagged Ruling names the file" % (before, after or "no key"))
                    break

        if value == "live":
            if kept and source == path and not repos.tracked(path):
                add("unguarded", where(path), "the file is live and no version control keeps its earlier versions")
            continue

        top = repos.of(source)
        if not top or repos.of(path) != top or not repos.tracked(path):
            continue
        start = repos.run_start(source, value, getval)
        if start is None:
            continue
        rel = repos.rel(top, path)
        base = repos.show(top, start, rel)
        if base is None:
            start = (repos.history(path) or [""])[-1]
            base = repos.show(top, start, rel) if start else None
        if base is None:
            continue
        guarded += 1
        keys = split_front(read(path))[0] if source == path else {}
        archive = archive_of(path, keys) if value == "rolling" else set()
        on_top = str(keys.get("newest", "")).strip() == "first"
        # A line is held from the commit that first holds it. A later commit
        # that keeps the record becomes the new ground. One that breaks it is
        # passed over, so a record that was put right again is not named.
        for commit in repos.since(top, start, rel):
            text = repos.show(top, commit, rel)
            if text is not None and compare(value, base, text, archive, on_top) is None:
                base = text
        what = compare(value, base, read(path), archive, on_top)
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
        for rel in repos.ask(top, "what stood in %s" % where(folder), "ls-tree", "-r", "--name-only", "-z", start, "--",
                             repos.rel(top, folder) + "/").split("\0"):
            if rel and not os.path.exists(os.path.join(top, rel)):
                add("frozen", rel, "the file left a folder whose records are %s" % value)

    note("files whose history may not change: %d, compared with their commits" % guarded)


# ---- running

def check_version(root, repos, add, note, name=None):
    """Name a file that says a version of its own."""
    told, name = name is not None, (name or "VERSION").replace("\\", "/")
    home = os.path.join(root, name)
    number = read(home).strip() if os.path.isfile(home) else None
    if number is None and told:
        add("version", name, "the home that the check was told is not there")
        return
    said = []
    listed = repos.ask(root, "which files it tracks", "ls-files", "-z") if repos.of(os.path.join(root, "a file")) else ""
    for rel in listed.split("\0"):
        if not rel.lower().endswith(".md") or rel == name:
            continue
        try:
            value = split_front(read(os.path.join(root, rel)))[0].get("version")
        except (OSError, ValueError):
            continue
        if value is not None:
            said.append((rel, str(value).strip()))
    if number is None:
        note("version number: not checked, since no file %s stands" % name + ("; a version is said in " + ", ".join(r for r, _ in said) if said else ""))
        return
    note("version: %s" % (short(number) or "empty"))
    for rel, value in said:
        if value.lstrip("v") != number:
            add("version", rel, "the file says %s and `%s` says %s" % (short(value), name, short(number)))


def run(root, folder=FOLDER, reports=None, cap=None, now=None, version=None):
    """Return the notes and the findings. A finding is (kind, where, what)."""
    root = os.path.realpath(root)
    ddir, rdir = homes(root, folder, reports)
    notes, findings = [], []
    now = now or dt.datetime.now()

    def add(*finding):
        findings.append(finding)

    check_homes(root, ddir, rdir, add)
    with contextlib.closing(Repos(root)) as repos:
        check_board(root, ddir, rdir, cap, now, repos, add, notes.append)
        check_keys(root, ddir, repos, add, notes.append)
        check_version(root, repos, add, notes.append, version)
    for place, questions in repos.failed.items():
        (about, complaint), others = questions[0], len(questions) - 1
        more = ", nor %d other thing%s" % (others, "s" * (others > 1)) if others else ""
        add("unread", called(place, root),
            "git could not say %s%s: \"%s\"; what hangs on it is not checked" % (about, more, short(complaint, 160)))
    return notes, findings


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".", help="the project's main checkout")
    p.add_argument("--folder", default=FOLDER, help="the framework's folder in the project, under the root")
    p.add_argument("--reports", help="the home of the reports, under the root, where it is another than `reports/` in that folder")
    p.add_argument("--cap", type=int, default=None, help="the state's cap in lines; else the board's key `cap`, else 100")
    p.add_argument("--version-home", default=None, help="the file that holds the version number and nothing else, under the root; else `VERSION`")
    a = p.parse_args(argv)
    now = dt.datetime.now()
    notes, findings = run(a.root, a.folder, a.reports, a.cap, now, a.version_home)
    out = ["The Director's check, %s, %s" % (now.strftime("%Y-%m-%d %H:%M"), os.path.realpath(a.root))]
    out += ["  " + n for n in notes]
    out += ["%-9s %s: %s" % f for f in findings]
    out.append("Nothing found." if not findings else "%d found." % len(findings))
    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8", "replace"))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())

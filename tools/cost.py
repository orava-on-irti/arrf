#!/usr/bin/env python3
"""What the framework's files cost a role to read.

Counts the characters of the files that each role reads in each situation and
turns them into tokens by a stated number of characters to a token. It reads
the framework's folder and changes nothing.

    python tools/cost.py [--root <the framework's folder>]
                         [--chars-per-token 2.3] [--context 200000]

The situations, for each file in `roles/` that names a role:
    start        the role file, `roles/holding-a-role.md`, the sheet and what
                 else the role file names as read at every start. Paid at
                 every start and again after each compaction or resume. The
                 Director's start also holds its notes, its board and its roster.
    with a task  the start, `roles/holding-a-task.md` and the task's file.
    first start  the Director alone, once in a project: the start,
                 `roles/director/setup.md`, `roles/director/harness.md`
                 and the board's design.
    everything   with a task, the first start, every file in the role's own
                 folder and every file of the framework that the role file or
                 `roles/holding-a-role.md` names. Files that those files name
                 in turn are not followed, and a tool that is named is counted
                 though it is run and not read. No session reads all of it at
                 once.

A project's own files are not the framework's, so the templates stand in for
them: the sheet, the Director's notes, the board, the roster and one task,
each as it is copied, comments and all. A project's own files grow past them.

What the count cannot see. The tokens are an estimate: a harness counts with
its own tokenizer, and the number of characters to a token is told to this
tool and not measured by it. The figure that it takes when none is told, 2.3,
was picked from one real start on one model, where the reads came out between
2.2 and 2.6 characters to a token by what is taken off for the session's own
writing. Another model gives another figure. The inbox, the newest report,
the rulings and the goal that a Director reads at a start are the project's
and are not counted. Neither is the skill's own file, the output of a tool
that a role runs, what a harness adds of its own, nor what a role's work
costs.

Only the standard library is used.
"""
import argparse
import io
import os
import re
import sys

PAGE = "roles/holding-a-role.md"
TASK_PAGE = "roles/holding-a-task.md"
SHEET = "templates/directors-sheet.md"
NOTES = "templates/directors-notes.md"
BOARD = "templates/directors-board.md"
ROSTER = "templates/tasks-roster.md"
TASK = "templates/task.md"
SETUP = "roles/director/setup.md"
HARNESS = "roles/director/harness.md"
BOARD_DESIGN = "Design/directors-board.md"
NAMED = re.compile(r"`((?:Design|roles|templates|tools)/[\w./-]+\.\w+)`")


def read(root, rel):
    """Return a file's text, or None where it does not stand."""
    path = os.path.join(root, *rel.split("/"))
    if not os.path.isfile(path):
        return None
    with io.open(path, encoding="utf-8", errors="replace", newline="") as f:
        return f.read().replace("\r\n", "\n")


def front(text):
    """Return the frontmatter's keys."""
    lines = text.lstrip("\ufeff").split("\n")
    keys = {}
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() == "---":
                return keys
            m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
            if m:
                keys[m.group(1)] = m.group(2).strip()
    return {}


def roles(root):
    """Return the name of each role file: a file in `roles/` whose frontmatter has `label`."""
    found = []
    folder = os.path.join(root, "roles")
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if name.endswith(".md"):
            keys = front(read(root, "roles/" + name) or "")
            if keys.get("label"):
                found.append(name[:-3])
    return found


def named(root, rel):
    """Return the framework's files that a file names, in the order it names them."""
    out = []
    for m in NAMED.finditer(read(root, rel) or ""):
        if m.group(1) not in out and read(root, m.group(1)) is not None:
            out.append(m.group(1))
    return out


def at_every_start(root, role):
    """Return the framework's files that the role file says are read at every start."""
    for line in (read(root, "roles/%s.md" % role) or "").split("\n"):
        if "at every start" in line:
            return [m.group(1) for m in NAMED.finditer(line.split("at every start")[0])]
    return []


def own_folder(root, role):
    folder = os.path.join(root, "roles", role)
    if not os.path.isdir(folder):
        return []
    return ["roles/%s/%s" % (role, n) for n in sorted(os.listdir(folder)) if n.endswith(".md")]


def situations(root, role):
    """Return each situation of a role with the files that are read in it."""
    def uniq(files):
        seen = []
        for f in files:
            if f not in seen and read(root, f) is not None:
                seen.append(f)
        return seen

    director = role == "director"
    start = ["roles/%s.md" % role, PAGE] + at_every_start(root, role) + [SHEET] + ([NOTES, BOARD, ROSTER] if director else [])
    task = start + [TASK_PAGE, TASK]
    rows = [("start", uniq(start)), ("with a task", uniq(task))]
    first = start + [SETUP, HARNESS, BOARD_DESIGN] if director else []
    if director:
        rows.append(("first start", uniq(first)))
    everything = task + first + own_folder(root, role) + named(root, "roles/%s.md" % role) + named(root, PAGE)
    rows.append(("everything", uniq(everything)))
    return rows


def chars(root, files):
    return sum(len(read(root, f) or "") for f in files)


def table(root, per_token, context):
    """Return the table as lines of markdown."""
    lines = ["| Role | Situation | Files | Characters | Tokens, about | Share of %s |" % f"{context:,}",
             "|---|---|---|---|---|---|"]
    for role in roles(root):
        for name, files in situations(root, role):
            n = chars(root, files)
            tokens = int(round(n / per_token, -2))
            lines.append("| %s | %s | %d | %s | %s | %.1f%% |" % (
                role, name, len(files), f"{n:,}", f"{tokens:,}", 100.0 * tokens / context))
    return lines


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   help="the framework's folder; else the folder above this tool")
    p.add_argument("--chars-per-token", type=float, default=2.3,
                   help="how many characters are taken as one token")
    p.add_argument("--context", type=int, default=200000, help="a session's context in tokens")
    p.add_argument("--files", action="store_true", help="list the files of each situation under the table")
    a = p.parse_args(argv)
    if not 0 < a.chars_per_token < float("inf") or a.context <= 0:
        p.error("the figures must be above zero")
    found = roles(a.root)
    if not found:
        print("No role file stands in %s." % os.path.join(a.root, "roles"))
        return 1
    print("\n".join(table(a.root, a.chars_per_token, a.context)))
    if a.files:
        for role in found:
            for name, files in situations(a.root, role):
                print("\n%s, %s:" % (role, name))
                for f in files:
                    print("  %7s  %s" % (f"{len(read(a.root, f)):,}", f))
    return 0


if __name__ == "__main__":
    sys.exit(main())

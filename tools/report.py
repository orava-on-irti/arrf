#!/usr/bin/env python3
"""Makes and checks the Director's reports (Design/directors-report.md).

    python tools/report.py [<where>] new <kind> <slug>
    python tools/report.py [<where>] check [<name>] [--first 45] [--whole 70] [--first-ends "New since the last report"]
    python tools/report.py [<where>] list
    python tools/report.py [<where>] archive [--keep 40] [--down-to 20]

<where> is the same as for `check.py`: `--root <project>`, `--folder .arrf`,
and `--reports <home>` where the reports are not in that folder's `reports/`.

`new` makes the file with its name and its frontmatter, `kind`, `date`,
`previous` and `changes: append`, where the folder stands under the root. The
first report has no key `previous`. It writes one line above the headline of
each report whose calls still wait:
    > Replaced by `<the new report's name>`, <YYYY-MM-DD HH:MM>.
A call is answered when a line under `## Answer` names it, as `call 1` or `1A`.

On `check`:
    name        no report stands, the file is not in the home, or its name does not match
    frontmatter a key is missing or differs from the name, or `previous` is not the report before it
    headline    the body holds not exactly one line starting with `# `, or that line has no text
    size        the first screen or the whole report is over its cap
    open        another report still holds calls that wait

How the size is counted. A heading is one line. A list item, a table row and a
paragraph are one line for each 100 characters and one for what is left over.
Not counted are the frontmatter, blank lines, a table's rule (`|---|`), a line
that starts with `<!--`, the "Replaced by" line and all from `## Answer` on.

What it does not check. Whether the headline says the state, whether every
claim has a record behind it, and whether a sent report was changed. The
last is `check.py`'s `append` finding, where version control tracks the home,
as `.arrf/` does with its own. It holds each line from the first
commit that has it, so a report is committed when it is sent and not before.
"""
import argparse
import datetime as dt
import io
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check import FOLDER, count, homes, read, split_front


NAME = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-(\d{2})(\d{2})-([a-z]+)-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")


def replaced(text):
    for line in split_front(text)[1].split("\n"):
        if line.startswith("# "):
            break
        if line.startswith("> Replaced by"):
            return True
    return False


def calls(text):
    out, on = [], False
    for line in split_front(text)[1].split("\n"):
        if line.startswith("## "):
            on = line.strip() == "## Needs you"
            continue
        if on:
            m = re.match(r"^### (\d+)\.", line)
            if m:
                out.append(int(m.group(1)))
    return out


def answered(text):
    """The calls that a line under `## Answer` names: "call 1", "calls 1 and 3",
    or the owner's own pasted answer, f.ex. `1A`."""
    lines = split_front(text)[1].split("\n")
    for i, line in enumerate(lines):
        if line.strip() == "## Answer":
            section = "\n".join(lines[i:])
            named = {int(n) for m in re.finditer(r"\bcalls?\s+(\d+(?:\s*(?:,|and)\s*\d+)*)", section)
                     for n in re.findall(r"\d+", m.group(1))}
            return named | {int(n) for n in re.findall(r"\b(\d+)[A-Z]\b", section)}
    return set()


def waiting(text):
    if replaced(text):
        return []
    return sorted(n for n in calls(text) if n not in answered(text))


def sizes(text, first_ends):
    kept = []
    for line in split_front(text)[1].split("\n"):
        if line.strip() == "## Answer":
            break
        if not line.startswith("> Replaced by"):
            kept.append(line)
    whole = count("\n".join(kept))
    first = None
    for i, line in enumerate(kept):
        if line.strip() == "## " + first_ends:
            end = next((j for j in range(i + 1, len(kept)) if kept[j].startswith("## ")), len(kept))
            first = count("\n".join(kept[:end]))
            break
    return first, whole


def standing(home):
    if not os.path.isdir(home):
        return []
    return sorted(n for n in os.listdir(home) if NAME.match(n) and os.path.isfile(os.path.join(home, n)))


def _archived(home, name):
    if not name or not os.path.isdir(os.path.join(home, "archive")):
        return False
    return any(name in files for _dir, _dirs, files in os.walk(os.path.join(home, "archive")))


def new(home, kind, slug, now):
    name = "%s-%s-%s.md" % (now.strftime("%Y-%m-%d-%H%M"), kind, slug)
    if not NAME.match(name):
        raise ValueError("%s is not a report's name: the kind is small letters, the slug small letters and digits with hyphens between" % name)
    if os.path.exists(os.path.join(home, name)):
        raise ValueError("%s already stands in %s" % (name, home))
    before = standing(home)
    previous = before[-1] if before else None
    date = now.strftime("%Y-%m-%d %H:%M")
    os.makedirs(home, exist_ok=True)
    text = "---\nkind: %s\ndate: %s\n%schanges: append\n---\n\n# \n" % (kind, date, ("previous: %s\n" % previous) if previous else "")
    with io.open(os.path.join(home, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    marked = []
    for other in before:
        path = os.path.join(home, other)
        with io.open(path, encoding="utf-8", newline="") as f:
            raw = f.read()
        if not waiting(raw.replace("\r\n", "\n")):
            continue
        eol = "\r\n" if "\r\n" in raw else "\n"
        lines = raw.split(eol)
        at = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
        if at is None:
            at = next((j + 1 for j in range(1, len(lines)) if lines[j].strip() == "---"), 0) if lines and lines[0].strip() == "---" else 0
        lines[at:at] = ["> Replaced by `%s`, %s." % (name, date), ""]
        with io.open(path, "w", encoding="utf-8", newline="") as f:
            f.write(eol.join(lines))
        marked.append(other)
    return name, marked


def check(home, name=None, first_cap=45, whole_cap=70, first_ends="New since the last report"):
    names = standing(home)
    if name is None:
        if not names:
            return [("name", "no report stands in %s" % home)]
        name = names[-1]
    if not NAME.match(name):
        return [("name", "%s is not named YYYY-MM-DD-HHMM-<kind>-<slug>.md" % name)]
    if not os.path.isfile(os.path.join(home, name)):
        return [("name", "%s is not in %s" % (name, home))]
    text = read(os.path.join(home, name))
    keys, body = split_front(text)
    m = NAME.match(name)
    findings = []
    if keys.get("kind") != m.group(6):
        findings.append(("frontmatter", "`kind` is %s and the name says %s" % (keys.get("kind"), m.group(6))))
    want = "%s-%s-%s %s:%s" % m.groups()[:5]
    if keys.get("date") != want:
        findings.append(("frontmatter", "`date` is %s and the name says %s" % (keys.get("date"), want)))
    if keys.get("changes") != "append":
        findings.append(("frontmatter", "`changes` is %s and not `append`" % keys.get("changes")))
    at = names.index(name)
    prev = keys.get("previous")
    if at == 0 and prev is not None and not _archived(home, prev):
        findings.append(("frontmatter", "`previous` is %s and no such report stands before it" % prev))
    elif at > 0 and prev != names[at - 1]:
        findings.append(("frontmatter", "`previous` is %s and the report before it is %s" % (prev, names[at - 1])))
    cut = []
    for line in body.split("\n"):
        if line.strip() == "## Answer":
            break
        cut.append(line)
    heads = [line for line in cut if line.startswith("# ")]
    if len(heads) != 1:
        findings.append(("headline", "the report holds %d lines that begin with `# `, and one is wanted" % len(heads)))
    elif not heads[0][2:].strip():
        findings.append(("headline", "the headline is empty"))
    first, whole = sizes(text, first_ends)
    if first is not None and first > first_cap:
        findings.append(("size", "the first screen has %d lines, the cap is %d" % (first, first_cap)))
    if whole > whole_cap:
        findings.append(("size", "the report has %d lines, the cap is %d" % (whole, whole_cap)))
    for other in names:
        if other != name:
            waits = waiting(read(os.path.join(home, other)))
            if waits:
                findings.append(("open", "%s is still open, calls %s wait" % (other, ", ".join(str(n) for n in waits))))
    return findings


def listing(home):
    names = standing(home)
    last = names[-1] if names else None
    rows = []
    for name in reversed(names):
        text = read(os.path.join(home, name))
        waits = waiting(text)
        if waits:
            state = "open, calls %s wait" % ", ".join(str(n) for n in waits)
        elif replaced(text):
            state = "replaced"
        elif name == last and not calls(text):
            state = "open"
        else:
            state = "closed"
        rows.append((name, state))
    return [r for r in rows if r[1].startswith("open")] + [r for r in rows if not r[1].startswith("open")]


def archive(home, keep=40, down_to=20):
    names = standing(home)
    if len(names) <= keep:
        return []
    states = dict(listing(home))
    days = []
    for name in names:
        if name[:10] not in days:
            days.append(name[:10])
    moved, left = [], len(names)
    for day in days:
        if left <= down_to or day == days[-1]:
            break
        for name in names:
            if name[:10] != day or states.get(name, "").startswith("open"):
                continue
            dest_dir = os.path.join(home, "archive", name[:7])
            dest = os.path.join(dest_dir, name)
            stem = name[:-3]
            folder = os.path.join(home, stem)
            if os.path.exists(dest) or (os.path.isdir(folder) and os.path.exists(os.path.join(dest_dir, stem))):
                raise ValueError("%s already stands in the archive, nothing more was moved" % name)
            os.makedirs(dest_dir, exist_ok=True)
            shutil.move(os.path.join(home, name), dest)
            if os.path.isdir(folder):
                shutil.move(folder, os.path.join(dest_dir, stem))
            left -= 1
            moved.append(name)
    return moved


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".")
    p.add_argument("--folder", default=FOLDER)
    p.add_argument("--reports")
    sub = p.add_subparsers(dest="cmd", required=True)
    pn = sub.add_parser("new")
    pn.add_argument("kind")
    pn.add_argument("slug")
    pc = sub.add_parser("check")
    pc.add_argument("name", nargs="?")
    pc.add_argument("--first", type=int, default=45)
    pc.add_argument("--whole", type=int, default=70)
    pc.add_argument("--first-ends", default="New since the last report")
    sub.add_parser("list")
    pa = sub.add_parser("archive")
    pa.add_argument("--keep", type=int, default=40)
    pa.add_argument("--down-to", type=int, default=20)
    args = p.parse_args(argv)
    home = homes(args.root, args.folder, args.reports)[1]
    if args.cmd == "new":
        if not os.path.isdir(os.path.join(args.root, args.folder)):
            print("No report was made: there is no %s in %s. The tool is run in the project's main checkout." % (args.folder, os.path.abspath(args.root)))
            return 1
        try:
            name, marked = new(home, args.kind, args.slug, dt.datetime.now())
        except ValueError as e:
            print(e)
            return 1
        print(os.path.join(home, name))
        for m in marked:
            print("marked as replaced: %s" % m)
        return 0
    if args.cmd == "check":
        findings = check(home, args.name, args.first, args.whole, args.first_ends)
        if findings:
            for kind, what in findings:
                print("%-12s%s" % (kind, what))
            print("%d found." % len(findings))
            return 1
        name = args.name or standing(home)[-1]
        first, whole = sizes(read(os.path.join(home, name)), args.first_ends)
        screen = "first screen %s of %s" % (first, args.first) if first is not None else "no section \"%s\", first screen not counted" % args.first_ends
        print("%s: %s, whole %s of %s" % (name, screen, whole, args.whole))
        return 0
    if args.cmd == "list":
        for name, state in listing(home):
            print("%s  %s" % (name, state))
        return 0
    try:
        moved = archive(home, args.keep, args.down_to)
    except ValueError as e:
        print(e)
        return 1
    for name in moved:
        print(name)
    print("%d moved." % len(moved))
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Tests for tools/report.py. Each builds a home of reports in a temporary folder.

    python tools/test_report.py
"""
import datetime as dt
import io
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report  # noqa: E402

CALL = "## Needs you\n\n### 1. May it go on?\n\n- **A:** Yes.\n- **B:** No.\n\n"
ANSWER = "## Answer\n\n- 2026-12-02 09:00, the owner in the chat, on call 1: \"1A\"\n"


def text(name, previous=None, body="## Next\n\n1. More work.\n", kind=None, date=None):
    m = report.NAME.match(name)
    keys = ["kind: %s" % (kind or m.group(6)),
            "date: %s" % (date or "%s-%s-%s %s:%s" % m.groups()[:5])]
    if previous:
        keys.append("previous: %s" % previous)
    keys.append("changes: append")
    return "---\n%s\n---\n\n# On course: the work goes on\n\n%s" % ("\n".join(keys), body)


class Home(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = os.path.realpath(self._tmp.name)
        self.home = os.path.join(self.root, ".arrf", "reports")

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, name, content):
        path = os.path.join(self.home, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with io.open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        return path

    def read(self, name):
        with io.open(os.path.join(self.home, name), encoding="utf-8", newline="") as f:
            return f.read()

    def kinds(self, *a, **k):
        return [f[0] for f in report.check(self.home, *a, **k)]


A = "2026-12-01-0900-status-first.md"
B = "2026-12-02-0800-decision-second.md"
C = "2026-12-03-1000-status-third.md"


class New(Home):
    def test_the_name_and_the_frontmatter_come_from_the_clock(self):
        name, marked = report.new(self.home, "status", "first-days", dt.datetime(2026, 12, 1, 9, 5))
        self.assertEqual(name, "2026-12-01-0905-status-first-days.md")
        self.assertEqual(marked, [])
        self.assertEqual(self.read(name), "---\nkind: status\ndate: 2026-12-01 09:05\nchanges: append\n---\n\n# \n")

    def test_previous_is_the_report_before(self):
        self.write(A, text(A))
        name, _ = report.new(self.home, "status", "next", dt.datetime(2026, 12, 2, 8, 0))
        self.assertIn("previous: %s\n" % A, self.read(name))

    def test_a_name_that_is_taken_or_malformed_is_refused(self):
        now = dt.datetime(2026, 12, 1, 9, 0)
        self.write(A, text(A))
        for kind, slug in (("status", "first"), ("status", "Two Words"), ("Status", "x"), ("status", "")):
            with self.assertRaises(ValueError):
                report.new(self.home, kind, slug, now)
        self.assertEqual(report.standing(self.home), [A])

    def test_a_report_whose_call_waits_is_marked_as_replaced(self):
        before = text(A, body=CALL)
        self.write(A, before)
        name, marked = report.new(self.home, "status", "next", dt.datetime(2026, 12, 2, 8, 0))
        self.assertEqual(marked, [A])
        line = "> Replaced by `%s`, 2026-12-02 08:00.\n\n" % name
        self.assertEqual(self.read(A), before.replace("# On course", line + "# On course"))
        self.assertEqual(report.waiting(self.read(A)), [])

    def test_a_marked_report_keeps_its_line_endings(self):
        before = text(A, body=CALL).replace("\n", "\r\n")
        with io.open(os.path.join(self.home, self.write(A, "")), "w", encoding="utf-8", newline="") as f:
            f.write(before)
        name, marked = report.new(self.home, "status", "next", dt.datetime(2026, 12, 2, 8, 0))
        self.assertEqual(marked, [A])
        line = "> Replaced by `%s`, 2026-12-02 08:00.\r\n\r\n" % name
        self.assertEqual(self.read(A), before.replace("# On course", line + "# On course"))

    def test_a_report_whose_calls_are_answered_is_left_as_it_is(self):
        before = text(A, body=CALL + ANSWER)
        self.write(A, before)
        _, marked = report.new(self.home, "status", "next", dt.datetime(2026, 12, 2, 8, 0))
        self.assertEqual(marked, [])
        self.assertEqual(self.read(A), before)


class Reading(Home):
    def test_calls_are_counted_under_needs_you_alone(self):
        t = text(A, body=CALL + "### 2. And this?\n\n## Next\n\n### 3. Not a call\n")
        self.assertEqual(report.calls(t), [1, 2])
        self.assertEqual(report.waiting(t), [1, 2])

    def test_an_answer_line_may_name_several_calls(self):
        t = text(A, body=CALL + "### 2. B?\n\n### 3. C?\n\n## Answer\n\n- 09:00, on calls 1 and 3: \"1A 3B\"\n")
        self.assertEqual(report.waiting(t), [2])

    def test_the_owners_pasted_answer_names_its_calls(self):
        t = text(A, body=CALL + "### 2. B?\n\n### 3. C?\n\n## Answer\n\nThe owner, 09:00:\n\n> \"Yes! 1A 3B\"\n")
        self.assertEqual(report.waiting(t), [2])

    def test_the_sizes_leave_out_the_answer_and_the_frontmatter(self):
        body = "## Needs you\n\nNothing.\n\n## New since the last report\n\n- **A fact**, checked.\n\n## Next\n\n1. More.\n\n"
        t = text(A, body=body + ANSWER)
        self.assertEqual(report.sizes(t, "New since the last report"), (5, 7))
        self.assertEqual(report.sizes(t, "No such section"), (None, 7))


class Check(Home):
    def test_a_sound_report_is_not_named(self):
        self.write(A, text(A))
        self.write(B, text(B, previous=A))
        self.assertEqual(report.check(self.home), [])
        self.assertEqual(report.check(self.home, A), [])

    def test_an_empty_home_and_a_wrong_name_are_named(self):
        self.assertEqual(self.kinds(), ["name"])
        self.write("notes.md", "# Notes\n")
        self.assertEqual(self.kinds("notes.md"), ["name"])
        self.assertEqual(self.kinds(A), ["name"])

    def test_each_fault_in_the_frontmatter_is_named(self):
        self.write(A, text(A))
        for content in (text(B, previous=A, kind="status"),
                        text(B, previous=A, date="2026-12-02 08:01"),
                        text(B, previous=A).replace("changes: append", "changes: live"),
                        text(B),
                        text(B, previous=C)):
            self.write(B, content)
            self.assertEqual(self.kinds(B), ["frontmatter"], content)
        self.write(A, text(A, previous=B))
        self.assertEqual(self.kinds(A), ["frontmatter"])

    def test_a_previous_report_in_the_archive_is_accepted(self):
        self.write("archive/2026-12/" + A, text(A))
        self.write(B, text(B, previous=A))
        self.assertEqual(report.check(self.home, B), [])

    def test_a_missing_or_second_headline_is_named(self):
        self.write(A, text(A).replace("# On course: the work goes on", "# "))
        self.assertEqual(self.kinds(), ["headline"])
        self.write(A, text(A) + "\n# A second headline\n")
        self.assertEqual(self.kinds(), ["headline"])

    def test_a_report_over_a_size_is_named(self):
        long = "## New since the last report\n\n" + "- A line.\n" * 10 + "\n## Next\n\n" + "1. A step.\n" * 10
        self.write(A, text(A, body=long))
        self.assertEqual(self.kinds(), [])
        self.assertEqual(self.kinds(first_cap=11), ["size"])
        self.assertEqual(self.kinds(whole_cap=22), ["size"])
        self.assertEqual(self.kinds(first_cap=11, whole_cap=22), ["size", "size"])

    def test_answer_lines_do_not_count_toward_the_size(self):
        self.write(A, text(A, body=CALL + ANSWER * 30))
        self.assertEqual(self.kinds(whole_cap=6), [])

    def test_a_second_open_report_is_named(self):
        self.write(A, text(A, body=CALL))
        self.write(B, text(B, previous=A))
        found = report.check(self.home, B)
        self.assertEqual([f[0] for f in found], ["open"])
        self.assertIn(A, found[0][1])
        self.write(A, text(A, body=CALL + ANSWER))
        self.assertEqual(report.check(self.home, B), [])


class Listing(Home):
    def test_open_reports_stand_first_and_then_the_newest(self):
        self.write(A, text(A, body=CALL))
        self.write(B, text(B, previous=A).replace("# On", "> Replaced by `x`, 2026-12-02 09:00.\n\n# On"))
        self.write(C, text(C, previous=B))
        self.assertEqual(report.listing(self.home),
                         [(C, "open"), (A, "open, calls 1 wait"), (B, "replaced")])

    def test_an_answered_report_and_an_older_one_without_calls_are_closed(self):
        self.write(A, text(A))
        self.write(B, text(B, previous=A, body=CALL + ANSWER))
        self.assertEqual(report.listing(self.home), [(B, "closed"), (A, "closed")])


class Archive(Home):
    def fill(self, days, each):
        names = []
        for d in range(1, days + 1):
            for h in range(each):
                name = "2026-11-%02d-%02d00-status-day.md" % (d, h)
                self.write(name, text(name, previous=names[-1] if names else None))
                names.append(name)
        return names

    def test_nothing_moves_at_the_cap_or_under_it(self):
        self.fill(10, 4)
        self.assertEqual(report.archive(self.home), [])
        self.assertEqual(len(report.standing(self.home)), 40)

    def test_the_oldest_whole_days_move_unchanged(self):
        names = self.fill(9, 5)
        before = self.read(names[0])
        moved = report.archive(self.home)
        self.assertEqual(sorted(moved), names[:25])
        self.assertEqual(report.standing(self.home), names[25:])
        with io.open(os.path.join(self.home, "archive", "2026-11", names[0]), encoding="utf-8", newline="") as f:
            self.assertEqual(f.read(), before)

    def test_an_open_report_and_the_newest_day_never_move(self):
        names = self.fill(2, 21)
        self.write(names[3], text(names[3], previous=names[2], body=CALL))
        os.makedirs(os.path.join(self.home, names[0][:-3]))
        moved = report.archive(self.home)
        self.assertEqual(sorted(moved), sorted(set(names[:21]) - {names[3]}))
        self.assertEqual(report.standing(self.home), [names[3]] + names[21:])
        self.assertTrue(os.path.isdir(os.path.join(self.home, "archive", "2026-11", names[0][:-3])))

    def test_a_name_that_is_already_in_the_archive_stops_the_move(self):
        names = self.fill(9, 5)
        self.write("archive/2026-11/" + names[0], "other\n")
        with self.assertRaises(ValueError):
            report.archive(self.home)
        self.assertEqual(self.read(names[0]), text(names[0]))


class Commands(Home):
    def setUp(self):
        super().setUp()
        os.makedirs(os.path.dirname(self.home))

    def test_the_exit_code_says_whether_something_was_found(self):
        root = self.root
        self.assertEqual(report.main(["--root", root, "check"]), 1)
        self.assertEqual(report.main(["--root", root, "new", "status", "first"]), 0)
        name = report.standing(self.home)[0]
        self.write(name, text(name))
        self.assertEqual(report.main(["--root", root, "check"]), 0)
        self.assertEqual(report.main(["--root", root, "list"]), 0)
        self.assertEqual(report.main(["--root", root, "archive"]), 0)
        self.assertEqual(report.main(["--root", root, "new", "status", "Bad Slug"]), 1)

    def test_the_first_report_goes_into_the_frameworks_folder(self):
        self.write(os.path.join(self.root, "reports", "coverage.md"), "# The project's own\n")
        self.assertEqual(report.main(["--root", self.root, "new", "status", "first"]), 0)
        self.assertEqual(len(report.standing(self.home)), 1)
        self.assertEqual(os.listdir(os.path.join(self.root, "reports")), ["coverage.md"])

    def test_the_same_options_as_the_checks_name_another_home(self):
        self.write(os.path.join(self.root, "lead", "reports", A), text(A))
        self.write(os.path.join(self.root, "shown", B), text(B))
        for where, code in (([], 1), (["--folder", "lead"], 0), (["--reports", "shown"], 0)):
            self.assertEqual(report.main(["--root", self.root] + where + ["check"]), code)

    def test_no_report_is_made_where_the_folder_does_not_stand(self):
        shutil.rmtree(os.path.join(self.root, ".arrf"))
        self.assertEqual(report.main(["--root", self.root, "new", "status", "first"]), 1)
        self.assertEqual(report.main(["--root", self.root, "--reports", "shown", "new", "status", "first"]), 1)
        self.assertEqual(os.listdir(self.root), [])


if __name__ == "__main__":
    unittest.main()

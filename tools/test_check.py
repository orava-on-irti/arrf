"""Tests for tools/check.py. Each builds a small project in a temporary folder.

    python tools/test_check.py
"""
import datetime as dt
import io
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402


def git(cwd, *args):
    subprocess.run(["git", "-C", cwd, "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                    "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false"] + list(args),
                   check=True, capture_output=True)


class Project(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = os.path.realpath(self._tmp.name)
        git(self.root, "init", "-q", "-b", "main")

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, rel, text):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with io.open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        return path

    def commit(self, message="a commit"):
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", message)

    def kinds(self, **kw):
        return sorted(f[0] for f in check.run(self.root, **kw)[1])

    def findings(self, **kw):
        return check.run(self.root, **kw)[1]


class TheCount(unittest.TestCase):
    def test_a_long_line_counts_once_for_every_hundred_characters(self):
        self.assertEqual(check.count("a" * 100), 1)
        self.assertEqual(check.count("a" * 101), 2)
        self.assertEqual(check.count("- " + "a" * 248), 3)

    def test_a_heading_counts_once_at_any_length(self):
        self.assertEqual(check.count("## " + "a" * 300), 1)

    def test_blank_lines_comments_and_a_tables_rule_are_not_counted(self):
        self.assertEqual(check.count("one\n\n<!-- a note -->\n|---|---|\n| a | b |\n"), 2)


class TheFrameworksFolder(Project):
    def test_inside_the_project_it_is_not_the_projects(self):
        inside = os.path.join(self.root, ".claude", "skills", "arrf")
        self.write(".claude/skills/arrf/roles/maker.md", "---\nchanges: live\n---\n")
        mine = self.write("notes.md", "---\nchanges: live\n---\n")
        self.assertEqual(list(check.walk(self.root, inside)), [mine])

    def test_as_the_project_itself_it_is_read(self):
        mine = self.write("notes.md", "---\nchanges: live\n---\n")
        self.assertEqual(list(check.walk(self.root, self.root)), [mine])


class TheKey(Project):
    def test_a_frozen_file_that_stands_is_not_named(self):
        self.write("r.md", "---\nchanges: frozen\n---\n\n# Result\n\n12 of 20.\n")
        self.commit()
        self.assertEqual(self.kinds(), [])

    def test_a_frozen_file_that_changed_is_named(self):
        self.write("r.md", "---\nchanges: frozen\n---\n\n# Result\n\n12 of 20.\n")
        self.commit()
        self.write("r.md", "---\nchanges: frozen\n---\n\n# Result\n\n14 of 20.\n")
        self.assertEqual(self.kinds(), ["frozen"])

    def test_a_frozen_file_changed_in_a_later_commit_is_named(self):
        self.write("r.md", "---\nchanges: frozen\n---\n\n# Result\n\n12 of 20.\n")
        self.commit()
        self.write("r.md", "---\nchanges: frozen\n---\n\n# Result\n\n14 of 20.\n")
        self.commit("a quiet change")
        self.assertEqual(self.kinds(), ["frozen"])

    def test_the_key_may_be_added_to_a_record(self):
        self.write("r.md", "# Result\n\n12 of 20.\n")
        self.commit()
        self.write("r.md", "---\nchanges: frozen\n---\n\n# Result\n\n12 of 20.\n")
        self.commit("the key")
        self.assertEqual(self.kinds(), [])

    def test_a_record_may_get_one_line_that_it_is_replaced(self):
        self.write("r.md", "---\nchanges: append\n---\n\n# Report\n\nOne call.\n")
        self.commit()
        self.write("r.md", "---\nchanges: append\n---\n\nReplaced by b.md, 2026-01-02 10:00.\n\n# Report\n\nOne call.\n\n## Answer\n\n- 1A\n")
        self.assertEqual(self.kinds(), [])

    def test_an_append_file_that_grew_at_its_end_is_not_named(self):
        self.write("j.md", "---\nchanges: append\n---\n\n- one\n- two\n")
        self.commit()
        self.write("j.md", "---\nchanges: append\n---\n\n- one\n- two\n- three\n")
        self.assertEqual(self.kinds(), [])

    def test_an_append_file_changed_above_its_end_is_named(self):
        self.write("j.md", "---\nchanges: append\n---\n\n- one\n- two\n")
        self.commit()
        self.write("j.md", "---\nchanges: append\n---\n\n- one, reworded\n- two\n- three\n")
        found = self.findings()
        self.assertEqual([f[0] for f in found], ["append"])
        self.assertIn("line 1 of 2", found[0][2])

    def test_a_line_added_in_a_later_commit_is_held(self):
        self.write("j.md", "---\nchanges: append\n---\n\n- one\n- two\n")
        self.commit()
        self.write("j.md", "---\nchanges: append\n---\n\n- one\n- two\n- three\n")
        self.commit("a third entry")
        self.write("j.md", "---\nchanges: append\n---\n\n- one\n- two\n- three, reworded\n- four\n")
        found = self.findings()
        self.assertEqual([f[0] for f in found], ["append"])
        self.assertIn("line 3 of 3", found[0][2])

    def test_a_record_that_was_put_right_is_not_named(self):
        self.write("j.md", "---\nchanges: append\n---\n\n- one\n- two\n")
        self.commit()
        self.write("j.md", "---\nchanges: append\n---\n\n- one, reworded\n- two\n")
        self.commit("a quiet change")
        self.assertEqual(self.kinds(), ["append"])
        self.write("j.md", "---\nchanges: append\n---\n\n- one\n- two\n- three\n")
        self.assertEqual(self.kinds(), [])
        self.commit("put right")
        self.assertEqual(self.kinds(), [])

    def test_a_rolling_file_may_move_entries_to_its_archive(self):
        self.write("log.md", "---\nchanges: rolling\narchive: old/\n---\n\n- one\n- two\n- three\n")
        self.commit()
        self.write("old/2026-01.md", "---\nchanges: append\n---\n\n- one\n")
        self.write("log.md", "---\nchanges: rolling\narchive: old/\n---\n\n- two\n- three\n- four\n")
        self.commit("the move")
        self.assertEqual(self.kinds(), [])

    def test_a_rolling_file_that_lost_an_entry_is_named(self):
        self.write("log.md", "---\nchanges: rolling\narchive: old/\n---\n\n- one\n- two\n- three\n")
        self.commit()
        self.write("log.md", "---\nchanges: rolling\narchive: old/\n---\n\n- two\n- three\n")
        found = self.findings()
        self.assertEqual([f[0] for f in found], ["append"])
        self.assertIn("neither the file nor its archive", found[0][2])

    def test_a_value_that_became_looser_is_named(self):
        self.write("r.md", "---\nchanges: frozen\n---\n\n# Result\n")
        self.commit()
        self.write("r.md", "---\nchanges: live\n---\n\n# Result, again\n")
        self.commit("looser")
        self.assertEqual(self.kinds(), ["loosened"])

    def test_a_value_made_looser_on_a_ruling_is_not_named(self):
        self.write("r.md", "---\nchanges: frozen\n---\n\n# Result\n")
        self.commit()
        self.write("r.md", "---\nchanges: live\n---\n\n# Result, again\n")
        self.write(".director/journal/2026-01.md",
                   "---\nchanges: append\n---\n\n- 2026-01-02 10:00. Ruling: r.md was frozen, now live, on the owner's word.\n")
        self.commit("looser, on a ruling")
        self.assertEqual(self.kinds(), [])

    def test_a_value_may_become_stricter(self):
        self.write("j.md", "---\nchanges: append\n---\n\n- one\n")
        self.commit()
        self.write("j.md", "---\nchanges: frozen\n---\n\n- one\n")
        self.commit("the month closed")
        self.assertEqual(self.kinds(), [])

    def test_a_live_file_outside_version_control_is_named(self):
        self.write("kept.md", "# A file\n")
        self.commit()
        self.write("state.md", "---\nchanges: live\n---\n\n# State\n")
        self.assertEqual(self.kinds(), ["unguarded"])

    def test_a_word_that_is_not_a_value_is_named(self):
        self.write("r.md", "---\nchanges: locked\n---\n\n# Result\n")
        self.commit()
        self.assertEqual(self.kinds(), ["value"])

    def test_a_folder_takes_its_value_from_its_index(self):
        self.write("results/index.md", "# Results\n\nChanges in this folder: frozen\n\n- a.csv\n")
        self.write("results/a.csv", "run,score\n1,12\n")
        self.commit()
        self.assertEqual(self.kinds(), [])
        # The index is live and the folder takes a new file.
        self.write("results/index.md", "# Results\n\nChanges in this folder: frozen\n\n- a.csv\n- b.csv\n")
        self.write("results/b.csv", "run,score\n2,14\n")
        self.commit("a new result")
        self.assertEqual(self.kinds(), [])
        self.write("results/a.csv", "run,score\n1,19\n")
        found = self.findings()
        self.assertEqual([(f[0], f[1]) for f in found], [("frozen", "results/a.csv")])

    def test_a_file_that_left_a_frozen_folder_is_named(self):
        self.write("results/index.md", "# Results\n\nChanges in this folder: frozen\n")
        self.write("results/a.csv", "run,score\n1,12\n")
        self.commit()
        os.remove(os.path.join(self.root, "results", "a.csv"))
        self.assertEqual([(f[0], f[1]) for f in self.findings()], [("frozen", "results/a.csv")])

    def test_a_file_s_own_key_outranks_its_folder(self):
        self.write("results/index.md", "# Results\n\nChanges in this folder: frozen\n")
        self.write("results/notes.md", "---\nchanges: live\n---\n\n# Notes\n")
        self.commit()
        self.write("results/notes.md", "---\nchanges: live\n---\n\n# Notes, rewritten\n")
        self.assertEqual(self.kinds(), [])

    def test_a_folder_of_the_director_s_own_is_read_from_its_own_repository(self):
        self.write(".gitignore", ".director/\n")
        self.commit()
        d = os.path.join(self.root, ".director")
        self.write(".director/journal/2026-01.md", "---\nchanges: append\n---\n\n- 2026-01-02 10:00. Change: one.\n")
        git(d, "init", "-q", "-b", "main")
        git(d, "add", "-A")
        git(d, "commit", "-q", "-m", "the folder")
        self.assertEqual(self.kinds(), [])
        self.write(".director/journal/2026-01.md", "---\nchanges: append\n---\n\n- 2026-01-02 10:00. Change: two.\n")
        self.assertEqual(self.kinds(), ["append"])


BOARD = """---
changes: live
---

# The Director's Board: a project

## Holder

- **Held by:** a session

## Lines of work

| Line of work | Held by | State | Now | Next mark | Checked |
|---|---|---|---|---|---|
| Parser | Dev | on course | Tokens | The grammar | %s |

- **Parser** asks whether the grammar holds.

## The owner's words
"""


class TheBoard(Project):
    def board(self, checked="2026-01-03 09:00, git log", extra=""):
        self.write(".director/board.md", BOARD % checked + extra)
        self.write("reports/2026-01-02-1000-status-first.md", "---\nkind: status\n---\n\n# On course\n")
        self.commit()

    def test_a_board_in_order_is_not_named(self):
        self.board()
        self.assertEqual(self.kinds(), [])

    def test_a_state_over_its_cap_is_named(self):
        self.board(extra="\n".join("- A line that stands on the board." for _ in range(120)) + "\n")
        self.assertEqual(self.kinds(), ["size"])
        self.assertEqual(self.kinds(cap=200), [])

    def test_a_row_checked_before_the_last_report_is_named(self):
        self.board(checked="2026-01-01 09:00, git log")
        self.assertEqual(self.kinds(), ["stale"])

    def test_a_row_that_is_told_and_not_checked_is_named(self):
        self.board(checked="told, not checked")
        self.assertEqual(self.kinds(), ["stale"])

    def test_a_long_entry_since_the_last_report_is_named(self):
        self.board()
        long = "x" * 900
        self.write(".director/journal/2026-01.md",
                   "---\nchanges: append\n---\n\n- 2026-01-01 08:00. Change: %s\n- 2026-01-03 08:00. Change: %s\n" % (long, long))
        self.commit()
        found = self.findings()
        self.assertEqual([f[0] for f in found], ["size"])
        self.assertIn("2026-01-03 08:00", found[0][2])

    def test_a_branch_the_board_does_not_name_is_named(self):
        self.board()
        git(self.root, "checkout", "-q", "-b", "side-work")
        self.write("side.md", "# Side\n")
        self.commit("side work")
        git(self.root, "checkout", "-q", "main")
        self.assertEqual([(f[0], f[1]) for f in self.findings()], [("unlisted", "side-work")])

    def test_an_inbox_with_lines_is_named(self):
        self.board()
        self.write(".director/inbox.md", "---\nchanges: live\n---\n\n# Inbox\n\n- 2026-01-03 10:00, Dev: the parser is done.\n")
        self.commit()
        self.assertEqual(self.kinds(), ["inbox"])

    def test_a_state_that_stood_still_while_commits_were_made_is_named(self):
        self.board()
        later = dt.datetime.now() + dt.timedelta(hours=30)
        self.assertEqual(self.kinds(now=later), ["silence"])

    def test_a_project_with_no_board_is_still_checked_for_its_keys(self):
        self.write("r.md", "---\nchanges: frozen\n---\n\n# Result\n")
        self.commit()
        notes, found = check.run(self.root)
        self.assertEqual(found, [])
        self.assertTrue(any("no board" in n for n in notes))



class TheVersion(Project):
    def test_a_project_with_no_home_is_not_named(self):
        self.write("a.md", "---\nversion: 3.0.0\nchanges: live\n---\n\n# A\n")
        self.commit()
        notes, found = check.run(self.root)
        self.assertEqual(found, [])
        self.assertTrue(any("no home" in n and "a.md" in n for n in notes))

    def test_a_home_that_the_check_was_told_and_is_not_there_is_named(self):
        self.write("a.md", "# A\n")
        self.commit()
        self.assertEqual([f[:2] for f in self.findings(version="pkg/VERSION")], [("version", "pkg/VERSION")])

    def test_a_file_that_says_the_same_number_is_not_named(self):
        self.write("VERSION", "1.2.0\n")
        self.write("a.md", "---\nversion: v1.2.0\nchanges: live\n---\n\n# A\n")
        self.commit()
        notes, found = check.run(self.root)
        self.assertEqual(found, [])
        self.assertIn("version: 1.2.0", notes)

    def test_a_file_that_says_another_number_is_named(self):
        self.write("VERSION", "1.2.0\n")
        self.write("a.md", "---\nversion: 2.0.0\nchanges: live\n---\n\n# A\n")
        self.commit()
        self.assertEqual([f[:2] for f in self.findings()], [("version", "a.md")])

    def test_a_file_outside_version_control_is_not_read(self):
        self.write("VERSION", "1.2.0\n")
        self.write(".gitignore", "kept/\n")
        self.commit()
        self.write("kept/a.md", "---\nversion: 9.0.0\n---\n\n# A\n")
        self.assertEqual(self.kinds(), [])

    def test_another_home_is_read_when_it_is_named(self):
        self.write("pkg/number.txt", "2026.12\n")
        self.write("a.md", "---\nversion: 2026.11\nchanges: live\n---\n\n# A\n")
        self.commit()
        self.assertEqual([f[:2] for f in self.findings(version="pkg/number.txt")], [("version", "a.md")])


if __name__ == "__main__":
    unittest.main()

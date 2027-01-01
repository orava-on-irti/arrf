"""Tests for tools/check.py. Each builds a small project in a temporary folder.

    python tools/test_check.py
"""
import contextlib
import datetime as dt
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402
import report  # noqa: E402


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

    def test_an_append_file_that_says_newest_first_grows_on_top_alone(self):
        key = "---\nchanges: append\nnewest: first\n---\n\n"
        self.write("j.md", key + "# Log\n\nHow it is kept.\n\n## Two\n\ntwo\n\n## One\n\none\n")
        self.commit()
        for text, kinds in (
                ("## Three\n\nthree\n\n## Two\n\ntwo\n\n## One\n\none\n", []),
                ("## Two\n\ntwo\n\n## Three\n\nthree\n\n## One\n\none\n", ["append"]),
                ("## Two\n\ntwo\n\n## One\n\none\n\n## Three\n\nthree\n", ["append"]),
                ("## Three\n\nthree\n\n## Two\n\ntwo, reworded\n\n## One\n\none\n", ["append"]),
                ("## Two\n\ntwo\n", ["append"])):
            with self.subTest(text):
                self.write("j.md", key + "# Log\n\nHow it is kept.\n\n" + text)
                self.assertEqual(self.kinds(), kinds)
        self.write("j.md", key + "# Log\n\nHow it is kept.\n\n## Three\n\nthree\n\n## Two\n\ntwo\n\n## One\n\none\n")
        self.commit()
        self.write("j.md", key + "# Log\n\nHow it is kept.\n\n## Two\n\ntwo\n\n## One\n\none\n")
        self.assertEqual(self.kinds(), ["append"])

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
        self.write(".arrf/roles/director/journal/2026-01.md",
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
        self.write(".gitignore", ".arrf/\n")
        self.commit()
        d = os.path.join(self.root, ".arrf")
        self.write(".arrf/roles/director/journal/2026-01.md", "---\nchanges: append\n---\n\n- 2026-01-02 10:00. Change: one.\n")
        git(d, "init", "-q", "-b", "main")
        git(d, "add", "-A")
        git(d, "commit", "-q", "-m", "the folder")
        self.assertEqual(self.kinds(), [])
        self.write(".arrf/roles/director/journal/2026-01.md", "---\nchanges: append\n---\n\n- 2026-01-02 10:00. Change: two.\n")
        self.assertEqual(self.kinds(), ["append"])


class ManyRecords(Project):
    """Git is asked once for all records, and answers as if asked for each."""
    RECORD = "---\nchanges: append\n---\n\n- one\n- two\n"

    def side(self, there, here):
        """Commit one change on a branch and one on main, and join the two."""
        git(self.root, "checkout", "-q", "-b", "side")
        there()
        self.commit("on the side")
        git(self.root, "checkout", "-q", "main")
        here()
        self.commit("on main")

    def merge(self, *how):
        git(self.root, "merge", "-q", "--no-ff", "-m", "the two joined", *how, "side")

    def test_the_calls_of_git_do_not_grow_with_the_records(self):
        def calls():
            with mock.patch.object(check.subprocess, "run", wraps=subprocess.run) as run, \
                    mock.patch.object(check.subprocess, "Popen", wraps=subprocess.Popen) as popen:
                self.assertEqual(self.kinds(), [])
                return run.call_count + popen.call_count
        for n in range(2):
            self.write("log/a%d.md" % n, self.RECORD)
        self.commit()
        few = calls()
        for n in range(12):
            self.write("log/more/%d/b.md" % n, self.RECORD)
        self.commit("more records")
        for n in range(12):
            self.write("log/more/%d/b.md" % n, self.RECORD + "- three\n")
        self.commit("each grew")
        self.assertEqual(calls(), few)

    def test_a_record_altered_on_a_branch_is_named_after_the_merge(self):
        self.write("j.md", self.RECORD)
        self.commit()
        self.side(lambda: self.write("j.md", self.RECORD.replace("one", "won")), lambda: self.write("a.md", "# A\n"))
        self.assertEqual(self.kinds(), [])
        self.merge()
        self.assertEqual([(f[0], f[1]) for f in self.findings()], [("append", "j.md")])

    def test_a_line_that_a_branch_brought_is_held(self):
        self.write("j.md", self.RECORD)
        self.commit()
        self.side(lambda: self.write("j.md", self.RECORD + "- three\n"), lambda: self.write("a.md", "# A\n"))
        self.merge()
        self.assertEqual(self.kinds(), [])
        self.write("j.md", self.RECORD + "- 3\n")
        self.assertIn("line 3 of 3", self.findings()[0][2])

    def test_a_record_that_two_sides_changed_is_held_as_the_merge_left_it(self):
        self.write("j.md", self.RECORD)
        self.commit()
        self.side(lambda: self.write("j.md", self.RECORD + "- there\n"), lambda: self.write("j.md", self.RECORD + "- here\n"))
        self.merge("-s", "ours", "--no-commit")
        self.write("j.md", self.RECORD + "- there\n- here\n")
        self.commit("both kept")
        self.assertEqual(self.kinds(), [])
        self.write("j.md", self.RECORD + "- there\n")
        self.assertIn("line 4 of 4", self.findings()[0][2])

    def test_a_record_that_moved_is_held_in_its_new_place(self):
        self.write("results/index.md", "# Results\n\nChanges in this folder: frozen\n")
        self.write("results/a.csv", "run,score\n1,12\n")
        self.write("old/j.md", self.RECORD)
        self.commit()
        os.makedirs(os.path.join(self.root, "new"))
        git(self.root, "mv", "old/j.md", "new/j.md")
        git(self.root, "mv", "results/a.csv", "new/a.csv")
        self.commit("the move")
        self.assertEqual([(f[0], f[1]) for f in self.findings()], [("frozen", "results/a.csv")])
        self.write("new/j.md", self.RECORD.replace("two", "2"))
        self.assertEqual(self.kinds(), ["append", "frozen"])

    def test_a_name_that_git_reads_as_a_pattern_is_held(self):
        for name in ("w[1].md", "a b\u00e4.md"):
            self.write(name, self.RECORD)
        self.commit()
        self.assertEqual(self.kinds(), [])
        for name in ("w[1].md", "a b\u00e4.md"):
            self.write(name, self.RECORD.replace("two", "2"))
        self.assertEqual(self.kinds(), ["append", "append"])


class WhereGitFails(Project):
    """An answer that did not come is found another way or told, and is never
    read as "no history"."""
    RECORD = "---\nchanges: append\n---\n\n- one\n- two\n"
    ALTERED = RECORD.replace("one", "won")

    def altered(self):
        self.write("log/j.md", self.RECORD)
        self.commit()
        self.write("log/j.md", self.ALTERED)

    def failing(self, word, rc=1):
        """Every call of git that holds the word gives nothing."""
        real = check.git_bytes

        def git_bytes(cwd, *args, **kw):
            return (rc, b"", "fatal: made to fail") if word in args else real(cwd, *args, **kw)
        return mock.patch.object(check, "git_bytes", git_bytes)

    def lose(self, name):
        """Take one object out of the repository."""
        out = subprocess.run(["git", "-C", self.root, "rev-parse", name], check=True, capture_output=True).stdout.decode().strip()
        path = os.path.join(self.root, ".git", "objects", out[:2], out[2:])
        os.chmod(path, 0o600)
        os.remove(path)

    def test_a_name_that_git_could_take_for_a_commit_hides_nothing(self):
        for name in ("HEAD", "head/x.txt"):
            with self.subTest(name):
                path = self.write(name, "x\n")
                self.altered()
                found = self.kinds()
                os.remove(path)
                if os.path.dirname(name):
                    os.rmdir(os.path.dirname(path))
                self.assertEqual(found, ["append"])

    def test_a_setting_that_follows_a_renamed_file_hides_nothing(self):
        self.write("old.md", self.RECORD)
        self.commit()
        git(self.root, "mv", "old.md", "new.md")
        self.commit("the move")
        self.write("new.md", self.ALTERED)
        with mock.patch.dict(os.environ, {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "log.follow", "GIT_CONFIG_VALUE_0": "true"}):
            self.assertEqual(self.kinds(), ["append"])
            self.commit("a quiet change")
            self.assertEqual(self.kinds(), ["append"])

    def test_a_setting_on_how_paths_are_read_hides_nothing(self):
        self.altered()
        for name in ("GIT_ICASE_PATHSPECS", "GIT_GLOB_PATHSPECS", "GIT_NOGLOB_PATHSPECS"):
            with self.subTest(name), mock.patch.dict(os.environ, {name: "1"}):
                self.assertEqual(self.kinds(), ["append"])

    def test_where_one_reading_for_all_fails_each_file_is_asked_about(self):
        self.altered()
        for word in ("rev-list", "--stdin"):
            with self.subTest(word), self.failing(word):
                self.assertEqual(self.kinds(), ["append"])

    def test_where_one_reading_for_all_comes_back_empty_each_file_is_asked_about(self):
        self.altered()
        with self.failing("--stdin", rc=0):
            self.assertEqual(self.kinds(), ["append"])

    def test_a_lost_commit_is_told(self):
        self.altered()
        self.lose("HEAD")
        found = self.findings()
        self.assertEqual([f[:2] for f in found], [("unread", "the project")])
        self.assertIn("log/j.md", found[0][2])

    def test_a_name_like_a_pattern_is_absent_where_it_was_deleted(self):
        """Git answers `show` with nothing, and no failure, where it takes the
        name for a pattern. The file is not an empty one there."""
        self.write("log/w[1].md", self.RECORD)
        self.commit()
        os.remove(os.path.join(self.root, "log", "w[1].md"))
        self.write("log/other.md", "---\nchanges: frozen\n---\n\n- another\n")
        self.commit("the record goes, another file comes")
        os.rename(os.path.join(self.root, "log", "other.md"), os.path.join(self.root, "log", "w[1].md"))
        self.commit("moved here")
        self.assertEqual(self.kinds(), [])
        with mock.patch.object(check, "plain", lambda rel: False):
            self.assertEqual(self.kinds(), [])

    def test_a_lost_branch_is_told(self):
        self.altered()
        os.remove(os.path.join(self.root, ".git", "refs", "heads", "main"))
        self.assertEqual(self.kinds(), ["unread"])

    def test_a_history_that_breaks_off_part_of_the_way_is_told(self):
        self.write("log/j.md", self.RECORD)
        self.commit()
        self.write("log/j.md", self.ALTERED)
        self.commit("a quiet change")
        self.write("log/j.md", self.ALTERED + "- three\n")
        self.commit("a third entry")
        self.lose("HEAD~2^{tree}")
        self.assertEqual(self.kinds(), ["unread"])

    def test_a_lost_text_is_told(self):
        self.altered()
        self.lose("HEAD:log/j.md")
        found = self.findings()
        self.assertEqual([f[:2] for f in found], [("unread", "the project")])
        self.assertIn("log/j.md", found[0][2])

    def test_a_list_of_files_that_git_cannot_read_is_told(self):
        self.altered()
        self.write(".git/index", "not an index")
        self.assertIn("unread", self.kinds())

    def test_a_repository_that_git_does_not_open_is_told(self):
        self.altered()
        with mock.patch.dict(os.environ, {"PATH": self.root}):
            notes, found = check.run(self.root)
        self.assertEqual([f[:2] for f in found], [("unread", "the project")])
        self.assertFalse(any("nothing here is under version control" in n for n in notes))

    def test_a_broken_repository_inside_a_sound_one_is_told(self):
        self.write(".gitignore", ".arrf/\n")
        self.commit()
        d = os.path.join(self.root, ".arrf")
        self.write(".arrf/roles/director/rulings.md", self.RECORD)
        git(d, "init", "-q", "-b", "main")
        git(d, "add", "-A")
        git(d, "commit", "-q", "-m", "the folder")
        self.assertEqual(self.kinds(), [])
        os.remove(os.path.join(d, ".git", "HEAD"))
        self.write(".arrf/roles/director/rulings.md", self.ALTERED)
        self.assertEqual([f[:2] for f in self.findings()], [("unread", ".arrf")])

    def test_a_project_with_no_commit_yet_is_not_named(self):
        self.write("j.md", self.RECORD)
        git(self.root, "add", "-A")
        self.assertEqual(self.kinds(), [])


class FromAHook(Project):
    """Git hands a hook its own repository in the environment. The records of
    another one, as `.arrf/` may be, are still read where they stand."""
    RECORD = WhereGitFails.RECORD
    ALTERED = WhereGitFails.ALTERED
    RULINGS = ".arrf/roles/director/rulings.md"

    def setUp(self):
        super().setUp()
        self.write(".gitignore", ".arrf/\nside/\nsaid.txt\n")
        self.write("x.txt", "one\n")
        self.write("live.md", "---\nchanges: live\n---\n")
        self.commit()
        self.inner(self.root)

    def inner(self, top):
        """An inner repository with a sound record, and a live file."""
        d = os.path.join(top, ".arrf")
        for rel, text in ((self.RULINGS, self.RECORD), (".arrf/n.md", "---\nchanges: live\n---\n")):
            self.write(os.path.join(os.path.relpath(top, self.root), rel), text)
        git(d, "init", "-q", "-b", "main")
        git(d, "add", "-A")
        git(d, "commit", "-q", "-m", "the folder")

    def said(self, top, *how):
        """What the check says in a hook that git runs at a commit."""
        out = os.path.join(self.root, "said.txt").replace(os.sep, "/")
        hook = self.write(".git/hooks/pre-commit", '#!/bin/sh\n"%s" "%s" --root "%s" > "%s" 2>&1\nexit 0\n' % tuple(
            w.replace(os.sep, "/") for w in (sys.executable, os.path.abspath(check.__file__), top, out)))
        os.chmod(hook, 0o755)
        with io.open(os.path.join(top, "x.txt"), "a", encoding="utf-8") as f:
            f.write("more\n")
        git(top, "commit", "-q", "-m", "a commit with a hook", *how)
        said = check.read(out)
        os.remove(out)
        return said

    def test_an_altered_record_of_an_inner_repository_is_named(self):
        side = os.path.join(self.root, "side")
        git(self.root, "worktree", "add", "-q", "-b", "side", side)
        self.inner(side)
        for top in (self.root, side):
            for how in (["-a"], ["x.txt"]):
                with self.subTest(top=os.path.relpath(top, self.root), how=how):
                    record = os.path.relpath(os.path.join(top, self.RULINGS), self.root)
                    said = self.said(top, *how)
                    self.assertNotIn("history may not change: 0", said)
                    self.assertIn("Nothing found.", said)
                    self.write(record, self.ALTERED)
                    said = self.said(top, *how)
                    self.assertIn("append    %s:" % self.RULINGS, said)
                    self.assertIn("\n1 found.", said)
                    self.write(record, self.RECORD)

    def test_a_repository_named_in_the_environment_is_not_read_for_another(self):
        self.write("j.md", self.RECORD)
        self.commit()
        self.write("j.md", self.ALTERED)
        self.write(self.RULINGS, self.ALTERED)
        with tempfile.TemporaryDirectory() as other:
            git(other, "init", "-q")
            at = os.path.join(other, ".git")
            for name, value in (("GIT_DIR", at), ("GIT_WORK_TREE", other), ("GIT_INDEX_FILE", os.path.join(at, "index")),
                                ("GIT_COMMON_DIR", at), ("GIT_OBJECT_DIRECTORY", os.path.join(at, "objects"))):
                with self.subTest(name), mock.patch.dict(os.environ, {name: value}):
                    with mock.patch.object(check, "git_bytes", wraps=check.git_bytes) as asked:
                        self.assertEqual(self.kinds(), ["append", "append"])
                    # The one running git gave every text, none was asked for again.
                    self.assertFalse([c for c in asked.call_args_list if "show" in c.args])

    def test_a_repository_kept_elsewhere_is_not_passed_over_without_a_word(self):
        with tempfile.TemporaryDirectory() as project:
            self.assertFalse(any("GIT_DIR" in n for n in check.run(project)[0]))
            with mock.patch.dict(os.environ, {"GIT_DIR": os.path.join(self.root, ".git"), "GIT_WORK_TREE": project}):
                notes, found = check.run(project)
        self.assertEqual(found, [])
        self.assertTrue(any("GIT_DIR" in n for n in notes))


class ACutHistory(Project):
    def setUp(self):
        super().setUp()
        self.write("j.md", WhereGitFails.RECORD)
        self.commit()
        self.write("j.md", WhereGitFails.ALTERED)
        self.commit("a quiet change")

    def test_a_cut_that_the_environment_names_is_not_made(self):
        head = subprocess.run(["git", "-C", self.root, "rev-parse", "HEAD"], check=True, capture_output=True).stdout.decode()
        with mock.patch.dict(os.environ, {"GIT_SHALLOW_FILE": self.write(".git/a-cut", head)}):
            self.assertEqual(self.kinds(), ["append"])

    def test_a_shallow_clone_says_that_its_history_is_cut(self):
        self.assertFalse(any("cut short" in n for n in check.run(self.root)[0]))
        with tempfile.TemporaryDirectory() as d:
            clone = os.path.join(d, "clone")
            git(d, "clone", "-q", "--depth", "1", "file:///" + self.root.replace(os.sep, "/").lstrip("/"), clone)
            notes, found = check.run(clone)
        self.assertEqual(found, [])
        self.assertTrue(any("cut short" in n for n in notes))


class TheReading(Project):
    """The history that is read once for all files is the one that git tells of
    each. Two lines of work are joined in it, with each part that git treats in
    its own way."""

    def setUp(self):
        super().setUp()
        self.out, self.at = [], {}
        self.add("start", 100, [], {"both": "1", "one": "1", "once/in": "1", '"l\\nb"': "1"})
        self.add("side1", 200, ["start"], {"both": "s"})
        self.add("main1", 300, ["start"], {"one": "m"})
        self.add("side2", 400, ["side1"], {"one": "s"})
        self.add("main2", 500, ["main1"], {"both": "m", "once/in": None, "once": "a file now"})
        self.add("side3", 600, ["side2"], {"both": "s3"})
        self.add("joined", 700, ["main2", "side3"], {"both": "m and s3", "one": "m", "once": "a file now", "once/in": None, '"l\\nb"': "2"})
        self.add("end", 800, ["joined"], {"both": "end"})
        subprocess.run(["git", "-C", self.root, "fast-import", "--quiet"], input="".join(self.out).encode(), check=True, capture_output=True)
        self.commits = self.told("log", "--format=%H")
        self.repos = check.Repos(self.root)
        self.repos.wanted = [os.path.join(self.root, n) for n in ("both", "one", "once")]

    def tearDown(self):
        self.repos.close()
        super().tearDown()

    def add(self, name, date, parents, files):
        self.at[name] = len(self.at) + 1
        self.out.append("commit refs/heads/main\nmark :%d\ncommitter t <t@example.invalid> %d +0000\ndata 1\nm\n" % (self.at[name], date))
        self.out += ["%s :%d\n" % ("merge" if i else "from", self.at[p]) for i, p in enumerate(parents)]
        self.out += ["D %s\n" % f if t is None else "M 100644 inline %s\ndata %d\n%s\n" % (f, len(t), t) for f, t in files.items()]

    def told(self, *args):
        return subprocess.run(["git", "-C", self.root] + list(args), check=True, capture_output=True).stdout.decode().split()

    def test_the_commits_of_each_file_are_those_that_git_names(self):
        for path in self.repos.wanted:
            rel = os.path.basename(path)
            with self.subTest(rel):
                self.assertEqual(self.repos.history(path), self.told("log", "--format=%H", "--", rel))

    def test_the_commits_since_another_are_those_that_git_names(self):
        for path in self.repos.wanted:
            rel = os.path.basename(path)
            for start in self.commits:
                with self.subTest(rel, start=start):
                    self.assertEqual(self.repos.since(self.root, start, rel),
                                     self.told("log", "--reverse", "--format=%H", start + "..HEAD", "--", rel))

    def test_the_texts_after_a_name_with_a_line_break_are_not_mixed_up(self):
        end, start = self.commits[0], self.commits[-1]
        asked = (end, "l\nb"), (end, "both"), (end, "one"), (start, "both"), (end, "once")
        self.assertEqual([self.repos.show(self.root, *a) for a in asked], ["2", "end", "m", "1", "a file now"])

    def test_a_name_that_a_mac_may_compose_is_asked_about_alone(self):
        self.assertTrue(check.plain("a b.md"))
        with mock.patch.object(check.sys, "platform", "darwin"):
            self.assertFalse(check.plain("b\u00e4.md"))
            self.assertTrue(check.plain("b.md"))


class TheHomes(Project):
    REPORT = "---\nkind: status\nchanges: append\n---\n\n# On course\n"

    def test_an_old_home_is_one_finding_until_it_is_moved(self):
        self.write(".director/board.md", "# Board\n")
        self.write("reports/2026-01-02-1000-status-first.md", self.REPORT)
        self.commit()
        found = self.findings()
        self.assertEqual([(f[0], f[1]) for f in found], [("old", ".director/, reports/")])
        os.makedirs(os.path.join(self.root, ".arrf", "roles"))
        os.rename(os.path.join(self.root, ".director"), os.path.join(self.root, ".arrf", "roles", "director"))
        self.assertEqual([f[1] for f in self.findings()], ["reports/"])
        os.rename(os.path.join(self.root, "reports"), os.path.join(self.root, ".arrf", "reports"))
        self.assertEqual(self.findings(), [])

    def test_an_old_folder_that_the_sheet_says_stays_is_not_named(self):
        self.write(".director/board.md", "# Board\n")
        for line, kinds in (("- `.director/` stays as evidence.", []), ("<!-- So may `.director/`. -->", ["old"])):
            with self.subTest(line):
                self.write(".arrf/roles/director/sheet.md", "# Sheet\n\n%s\n" % line)
                self.commit()
                self.assertEqual(self.kinds(), kinds)

    def test_what_was_left_behind_of_a_moved_report_is_named(self):
        self.write(".arrf/reports/2026-01-02-1000-status-first.md", self.REPORT)
        left = self.write("reports/2026-01-02-1000-status-first/map.svg", "<svg/>\n")
        self.commit()
        self.assertEqual([f[1] for f in self.findings()], ["reports/"])
        os.remove(left)
        os.rmdir(os.path.dirname(left))
        self.write("reports/archive/2026-01-01-1000-status-older.md", self.REPORT)
        self.assertEqual([f[1] for f in self.findings()], ["reports/"])

    def test_a_record_that_a_move_brought_is_not_held_against_the_file_that_left_its_path(self):
        def move(old, new):
            os.makedirs(os.path.dirname(os.path.join(self.root, new)), exist_ok=True)
            os.rename(os.path.join(self.root, old), os.path.join(self.root, new))
            self.commit()
        self.write("roles/taster/words.md", "---\nchanges: append\n---\n\n- one\n- two\n")
        self.commit()
        move("roles", "roles.old/roles")
        move("roles.old/roles/taster", "roles/taster")
        self.assertEqual(self.findings(), [])
        self.write("roles/taster/words.md", "---\nchanges: live\n---\n\n- one\n- two\n")
        self.commit()
        self.assertEqual(self.kinds(), ["loosened"])

    def test_the_copies_of_a_project_without_git_are_not_read(self):
        self.write(".arrf/copies/2026-01-02-1000/notes.md", "---\nchanges: often\n---\n")
        self.assertEqual(self.findings(), [])
        self.write("copies/notes.md", "---\nchanges: often\n---\n")
        self.assertEqual(self.kinds(), ["value"])

    def test_a_version_control_that_did_not_move_up_is_named(self):
        self.write(".arrf/roles/director/notes.md", "# Notes\n")
        git(os.path.join(self.root, ".arrf", "roles", "director"), "init", "-q")
        self.assertEqual(self.kinds(), ["old"])

    def test_a_projects_own_reports_are_not_named(self):
        self.write("reports/2026-12-01-0900-weekly-sales.md", "---\nkind: sales\n---\n\n# Sales\n")
        self.write("reports/2026-12-08-0900-weekly-sales.md", "# Sales\n")
        self.write("reports/coverage.md", self.REPORT)
        self.assertEqual(self.findings(), [])

    def test_reports_that_the_project_keeps_there_are_not_named_where_the_check_is_told(self):
        self.write("reports/2026-01-02-1000-status-first.md", self.REPORT)
        self.assertEqual(self.findings(reports="reports"), [])


class WithoutGit(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = os.path.realpath(self._tmp.name)
        for rel, text in ((".arrf/roles/director/board.md", BOARD % "2026-01-03 09:00, by reading"),
                          (".arrf/roles/director/journal/2026-01.md", "---\nchanges: append\n---\n\n- 2026-01-02 10:00. Change: one.\n"),
                          ("chapter.md", "---\nchanges: live\n---\n\n# One\n")):
            path = os.path.join(self.root, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with io.open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)

    def tearDown(self):
        self._tmp.cleanup()

    def look(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(report.main(["--root", self.root, "new", "status", "first"]), 0)
        notes, found = check.run(self.root)
        self.assertEqual([f[0] for f in found], ["stale"])
        self.assertIn("nothing here is under version control; no record is compared", notes)

    def test_a_folder_without_a_repository_ends_with_its_findings(self):
        self.look()

    def test_a_machine_without_the_command_ends_with_its_findings(self):
        with mock.patch.dict(os.environ, {"PATH": self.root}):
            self.assertIsNone(shutil.which("git"))
            self.look()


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
        self.write(".arrf/roles/director/board.md", BOARD % checked + extra)
        self.write(".arrf/reports/2026-01-02-1000-status-first.md", "---\nkind: status\n---\n\n# On course\n")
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

    def newest(self, **kw):
        return [n for n in check.run(self.root, **kw)[0] if n.startswith("newest report")]

    def test_one_option_names_a_folder_of_another_name(self):
        self.write("lead/roles/director/board.md", BOARD % "2026-01-03 09:00, git log")
        self.write("lead/reports/2026-01-02-1000-status-first.md", "# First\n")
        self.write("shown/2026-01-02-1100-status-other.md", "# Other\n")
        self.assertEqual(self.newest(folder="lead"), ["newest report: 2026-01-02-1000-status-first.md"])
        self.assertEqual(self.newest(folder="lead", reports="shown"), ["newest report: 2026-01-02-1100-status-other.md"])

    def test_a_report_in_the_folders_own_repository_may_be_replaced_and_not_reworded(self):
        self.write(".gitignore", ".arrf/\n")
        self.commit()
        d = os.path.join(self.root, ".arrf")
        os.makedirs(d)
        self.assertEqual(report.main(["--root", self.root, "new", "decision", "a"]), 0)
        home = os.path.join(d, "reports")
        first = os.path.join(home, os.listdir(home)[0])
        with io.open(first, "a", encoding="utf-8", newline="\n") as f:
            f.write("\n## Needs you\n\n### 1. May it go on?\n\n- **A:** Yes.\n")
        git(d, "init", "-q", "-b", "main")
        git(d, "add", "-A")
        git(d, "commit", "-q", "-m", "sent")
        self.assertEqual(report.main(["--root", self.root, "new", "status", "b"]), 0)
        with io.open(first, encoding="utf-8") as f:
            sent = f.read()
        self.assertIn("> Replaced by", sent)
        with io.open(first, "w", encoding="utf-8", newline="\n") as f:
            f.write(sent + "\n## Answer\n\n- On call 1: \"1A\"\n")
        self.assertEqual(self.kinds(), [])
        with io.open(first, "w", encoding="utf-8", newline="\n") as f:
            f.write(sent.replace("May it go on?", "Shall it stop?"))
        self.assertEqual(self.kinds(), ["append"])

    def test_a_row_that_is_told_and_not_checked_is_named(self):
        self.board(checked="told, not checked")
        self.assertEqual(self.kinds(), ["stale"])

    def test_a_long_entry_since_the_last_report_is_named(self):
        self.board()
        long = "x" * 900
        self.write(".arrf/roles/director/journal/2026-01.md",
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

    def test_a_branch_that_the_sheet_says_stays_is_not_named(self):
        self.board()
        git(self.root, "checkout", "-q", "-b", "side-work")
        self.write("side.md", "# Side\n")
        self.commit("side work")
        git(self.root, "checkout", "-q", "main")
        for line, kinds in (("- `side-work` stays: a result rests on it.", []), ("- side-work is spoken of here.", ["unlisted"]),
                            ("- `side-work-2` stays.", ["unlisted"])):
            with self.subTest(line):
                self.write(".arrf/roles/director/sheet.md", "---\nchanges: live\n---\n\n# Sheet\n\n## Homes\n\n%s\n" % line)
                self.assertEqual([k for k in self.kinds() if k != "unguarded"], kinds)

    def test_a_branch_that_a_named_one_holds_whole_is_not_named(self):
        self.board()
        git(self.root, "checkout", "-q", "-b", "first-half")
        self.write("side.md", "# Side\n")
        self.commit("first half")
        git(self.root, "checkout", "-q", "-b", "whole-piece")
        self.write("side.md", "# Side\n\nMore.\n")
        self.commit("second half")
        git(self.root, "checkout", "-q", "main")
        for line, names in (("- `whole-piece` stays.", []), ("- `first-half` stays.", ["whole-piece"])):
            with self.subTest(line):
                self.write(".arrf/roles/director/sheet.md", "---\nchanges: live\n---\n\n# Sheet\n\n%s\n" % line)
                self.assertEqual([f[1] for f in self.findings() if f[0] == "unlisted"], names)

    def test_an_inbox_with_lines_is_named(self):
        self.board()
        self.write(".arrf/roles/director/inbox.md", "---\nchanges: live\n---\n\n# Inbox\n\n- 2026-01-03 10:00, Dev: the parser is done.\n")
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
        self.assertTrue(any("not checked" in n and "a.md" in n for n in notes))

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

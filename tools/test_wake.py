#!/usr/bin/env python3
"""Tests for wake.py: python tools/test_wake.py"""
import datetime
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wake

HERE = os.path.dirname(os.path.abspath(__file__))
NOW = datetime.datetime(2026, 12, 26, 14, 0, 30)


class TheTime(unittest.TestCase):
    def test_each_form(self):
        for text, moment in (
                ("90s", (26, 14, 2, 0)), ("20m", (26, 14, 20, 30)), ("2h", (26, 16, 0, 30)), ("1h30m", (26, 15, 30, 30)),
                ("14:30", (26, 14, 30, 0)), ("8:05", (27, 8, 5, 0)), ("14:00", (27, 14, 0, 0)),
                ("2026-12-28 08:00", (28, 8, 0, 0)), ("2026-12-28T08:00", (28, 8, 0, 0))):
            with self.subTest(text):
                self.assertEqual(wake.until(text, NOW), datetime.datetime(2026, 12, *moment))

    def test_what_is_no_time_or_is_over(self):
        for text in ("", "0m", "20", "soon", "-5m", "25:00", "2026-12-26 13:00", "20 m"):
            with self.subTest(text), self.assertRaises(ValueError):
                wake.until(text, NOW)


class TheWait(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.file = os.path.join(self.folder.name, "inbox.md")
        self.now = NOW
        self.slept = 0

    def write(self, text):
        with open(self.file, "w", encoding="utf-8") as f:
            f.write(text)

    def wait(self, minutes=20, files=(), then=None, at=3, jump=0):
        """Wait on a clock of our own; `then` runs at the given sleep."""
        def sleep(seconds):
            self.slept += 1
            self.now += datetime.timedelta(seconds=seconds, minutes=jump)
            if then and self.slept == at:
                then()
        return wake.wait(NOW + datetime.timedelta(minutes=minutes), files, lambda: self.now, sleep)

    def test_it_ends_at_the_time_and_not_before(self):
        self.assertEqual(self.wait(), "the time has come")
        self.assertEqual(self.now, NOW + datetime.timedelta(minutes=20))

    def test_a_wait_that_a_sleeping_machine_held_says_how_late_it_is(self):
        self.assertIn("40 minutes late", self.wait(jump=60))

    def test_a_file_that_changes_appears_or_goes_ends_it(self):
        self.write("one")
        self.assertIn("has changed", self.wait(files=[self.file], then=lambda: self.write("two")))
        self.assertEqual(self.slept, 3)
        self.now, self.slept = NOW, 0
        self.assertIn("is gone", self.wait(files=[self.file], then=lambda: os.remove(self.file)))
        self.now, self.slept = NOW, 0
        self.assertIn("is there now", self.wait(files=[self.file], then=lambda: self.write("")))

    def test_a_file_written_again_with_the_same_contents_ends_nothing(self):
        self.write("one")
        self.assertEqual(self.wait(files=[self.file], then=lambda: self.write("one")), "the time has come")


class TheProgram(unittest.TestCase):
    def run_it(self, *how):
        return subprocess.run([sys.executable, os.path.join(HERE, "wake.py")] + list(how),
                              capture_output=True, text=True, encoding="utf-8", timeout=30)

    def test_it_says_that_it_waits_then_why_it_ended_and_the_note(self):
        told = self.run_it("1s", "Read the log. Älä unohda.")
        self.assertEqual(told.returncode, 0, told.stderr)
        first, second, third, note = told.stdout.splitlines()
        self.assertTrue(first.startswith("Waiting until"))
        self.assertIn("the time has come", second)
        self.assertIn("not the owner's word", third)
        self.assertEqual(note, "Read the log. Älä unohda.")

    def test_the_command_after_then_gets_the_wake_up_as_one_last_argument(self):
        say = "import sys; print('GOT', len(sys.argv), sys.argv[1], sys.argv[2])"
        told = self.run_it("1s", "Read the log.\nThen go on.", "--then", sys.executable, "-c", say, "--message")
        self.assertEqual(told.returncode, 0, told.stderr)
        got = [line for line in told.stdout.splitlines() if line.startswith("GOT")]
        self.assertEqual(len(got), 1)
        self.assertTrue(got[0].startswith("GOT 3 --message WAKE-UP at"))
        self.assertTrue(got[0].endswith("Read the log. Then go on."))

    def test_a_command_that_fails_is_told(self):
        told = self.run_it("1s", "x", "--then", sys.executable, "-c", "raise SystemExit(3)")
        self.assertEqual(told.returncode, 1)
        self.assertIn("ended with 3", told.stdout)

    def test_a_file_that_is_not_there_yet_is_said(self):
        ended = self.run_it("1s", "note", "--watch", "no-such-file.md")
        self.assertIn("no-such-file.md (not there now)", ended.stdout)

    def test_a_file_name_that_cannot_be_read_ends_with_2(self):
        if os.name != "nt":
            self.skipTest("only Windows forbids such a name")
        ended = self.run_it("1s", "note", "--watch", "a<b>?.md")
        self.assertEqual((ended.returncode, "Traceback" in ended.stderr), (2, False))

    def test_a_note_cannot_start_a_command_through_a_batch_file(self):
        if os.name != "nt":
            self.skipTest("only Windows has batch files")
        with tempfile.TemporaryDirectory() as folder:
            shim = os.path.join(folder, "say.cmd")
            with open(shim, "w") as f:
                f.write("@echo off\necho got it\n")
            told = self.run_it("1s", '5" & echo STARTED', "--then", shim)
            self.assertIn("got it", told.stdout)
            self.assertNotIn("STARTED", [line.strip(' "') for line in told.stdout.splitlines()])

    def test_a_time_a_file_or_a_command_that_it_cannot_use_is_an_error(self):
        for how in (("soon", "x"), ("1s", "x", "--watch", HERE), ("1s",), ("1s", "x", "--then", "no-such-program-here")):
            with self.subTest(how):
                told = self.run_it(*how)
                self.assertEqual(told.returncode, 2)
                self.assertEqual(told.stdout, "")


if __name__ == "__main__":
    unittest.main()

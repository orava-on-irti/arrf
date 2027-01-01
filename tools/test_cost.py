"""Tests for tools/cost.py. Each builds a framework's folder in a temporary folder.

    python tools/test_cost.py
"""
import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cost  # noqa: E402

ROLE = "---\nname: %s\nlabel: %s\n---\n\n# Role\n\n%s"


class Folder(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = os.path.realpath(self._tmp.name)
        self.write("roles/holding-a-role.md", "---\ntitle: Holding a role\n---\n" + "p" * 100)
        self.write("roles/holding-a-task.md", "---\ntitle: Holding a task\n---\n" + "t" * 50)
        self.write("templates/directors-sheet.md", "s" * 40)
        self.write("templates/task.md", "k" * 30)

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, rel, content):
        path = os.path.join(self.root, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with io.open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)

    def files(self, role, name):
        return dict(cost.situations(self.root, role))[name]


class Roles(Folder):
    def test_a_role_file_is_one_with_a_label(self):
        self.write("roles/maker.md", ROLE % ("maker", "Maker", ""))
        self.assertEqual(cost.roles(self.root), ["maker"])

    def test_the_two_pages_are_no_roles(self):
        self.assertEqual(cost.roles(self.root), [])

    def test_no_roles_folder_gives_no_roles(self):
        self.assertEqual(cost.roles(os.path.join(self.root, "nowhere")), [])


class Situations(Folder):
    def test_a_start_is_the_role_file_the_page_and_the_sheet(self):
        self.write("roles/maker.md", ROLE % ("maker", "Maker", ""))
        self.assertEqual(self.files("maker", "start"),
                         ["roles/maker.md", "roles/holding-a-role.md", "templates/directors-sheet.md"])

    def test_a_start_holds_what_the_role_file_names_as_read_at_every_start(self):
        self.write("roles/reviewer.md", ROLE % ("reviewer", "Reviewer",
                   "This file, `roles/holding-a-role.md`, `roles/holding-a-task.md` and the sheet are read at every start."))
        self.write("roles/maker.md", ROLE % ("maker", "Maker",
                   "This file and the sheet are read at every start, and `roles/holding-a-task.md` with the task."))
        self.assertIn("roles/holding-a-task.md", self.files("reviewer", "start"))
        self.assertNotIn("roles/holding-a-task.md", self.files("maker", "start"))

    def test_the_roster_is_the_directors_alone(self):
        self.write("roles/director.md", ROLE % ("director", "Director", ""))
        self.write("roles/maker.md", ROLE % ("maker", "Maker", ""))
        self.write("templates/tasks-roster.md", "r" * 10)
        self.assertIn("templates/tasks-roster.md", self.files("director", "start"))
        self.assertNotIn("templates/tasks-roster.md", self.files("maker", "everything"))

    def test_the_notes_are_the_directors_alone(self):
        self.write("roles/director.md", ROLE % ("director", "Director", ""))
        self.write("roles/maker.md", ROLE % ("maker", "Maker", ""))
        self.write("templates/directors-notes.md", "n" * 10)
        self.assertIn("templates/directors-notes.md", self.files("director", "start"))
        self.assertNotIn("templates/directors-notes.md", self.files("maker", "everything"))

    def test_everything_holds_the_first_start(self):
        self.write("roles/director.md", ROLE % ("director", "Director", ""))
        self.write("roles/director/setup.md", "u" * 10)
        self.write("Design/directors-board.md", "d" * 10)
        self.assertIn("roles/director/setup.md", self.files("director", "everything"))
        self.assertNotIn("Design/directors-board.md", self.files("director", "first start"))
        self.assertIn("Design/directors-board.md", self.files("director", "everything"))

    def test_a_task_adds_its_page_and_its_file(self):
        self.write("roles/maker.md", ROLE % ("maker", "Maker", ""))
        self.assertEqual(self.files("maker", "with a task")[3:],
                         ["roles/holding-a-task.md", "templates/task.md"])

    def test_the_director_starts_with_its_board_and_has_a_first_start(self):
        self.write("roles/director.md", ROLE % ("director", "Director", ""))
        self.write("templates/directors-board.md", "b" * 20)
        self.write("roles/director/setup.md", "u" * 10)
        self.assertIn("templates/directors-board.md", self.files("director", "start"))
        self.assertIn("roles/director/setup.md", self.files("director", "first start"))
        self.write("roles/director/harness.md", "h" * 10)
        self.assertIn("roles/director/harness.md", self.files("director", "first start"))

    def test_another_role_has_no_first_start(self):
        self.write("roles/maker.md", ROLE % ("maker", "Maker", ""))
        self.assertNotIn("first start", dict(cost.situations(self.root, "maker")))

    def test_everything_holds_the_own_folder_and_what_is_named(self):
        self.write("roles/maker.md", ROLE % ("maker", "Maker", "See `Design/tasks.md` and `Design/gone.md`."))
        self.write("roles/maker/handing-back.md", "h" * 10)
        self.write("Design/tasks.md", "d" * 10)
        files = self.files("maker", "everything")
        self.assertIn("roles/maker/handing-back.md", files)
        self.assertIn("Design/tasks.md", files)
        self.assertNotIn("Design/gone.md", files)

    def test_a_file_is_counted_once(self):
        self.write("roles/maker.md", ROLE % ("maker", "Maker", "See `roles/holding-a-role.md`."))
        files = self.files("maker", "everything")
        self.assertEqual(len(files), len(set(files)))

    def test_a_file_that_does_not_stand_is_left_out(self):
        self.write("roles/director.md", ROLE % ("director", "Director", ""))
        self.assertNotIn("templates/directors-board.md", self.files("director", "start"))


class Table(Folder):
    def test_the_tokens_are_the_characters_by_the_figure_it_was_told(self):
        head = "---\nlabel: Maker\n---\n"
        rest = cost.chars(self.root, ["roles/holding-a-role.md", "templates/directors-sheet.md"])
        self.write("roles/maker.md", head + "m" * (1200 - rest - len(head)))
        row = cost.table(self.root, 4.0, 200000)[2]
        self.assertEqual(row, "| maker | start | 3 | 1,200 | 300 | 0.1% |")

    def test_line_ends_of_another_system_are_not_counted_twice(self):
        self.write("roles/maker.md", "x")
        with io.open(os.path.join(self.root, "roles", "maker.md"), "w", encoding="utf-8", newline="") as f:
            f.write("a\r\nb\r\n")
        self.assertEqual(cost.chars(self.root, ["roles/maker.md"]), 4)

    def test_no_role_file_ends_with_one(self):
        self.assertEqual(cost.main(["--root", self.root]), 1)

    def test_it_writes_nothing(self):
        self.write("roles/maker.md", ROLE % ("maker", "Maker", ""))
        def tree():
            return sorted((os.path.join(d, n), os.path.getsize(os.path.join(d, n)))
                          for d, _, names in os.walk(self.root) for n in names)
        before = tree()
        cost.main(["--root", self.root, "--files"])
        self.assertEqual(before, tree())

    def test_a_figure_that_is_no_number_is_refused(self):
        self.write("roles/maker.md", ROLE % ("maker", "Maker", ""))
        for bad in ("nan", "inf", "0"):
            with self.assertRaises(SystemExit):
                cost.main(["--root", self.root, "--chars-per-token", bad])


if __name__ == "__main__":
    unittest.main()

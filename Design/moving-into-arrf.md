---
title: Moving a project into .arrf/
status: stands
changes: live
---

# Moving a project into `.arrf/`

This page is used once, by the Director of a project whose Director's folder is `.director/`. A project that is in `.arrf/` already and has no `notes.md` beside its Director's Sheet follows "A sheet that is still one file" alone. The layout that it leads to stands in `Design/directors-board.md` under "The files". The Director makes the move in one sitting, on the owner's yes. Before it asks, it looks for another live holder of its role in the project. With the question the owner hears that relative links in sent reports will no longer open, since the reports come to lie one folder deeper. Until the yes the Director works on in `.director/`, and the tools take `--folder .director --reports reports`. Nothing in a record is rewritten for the move: an old path in a journal, a ruling or a sent report stays as written.

1. The board's "In flight" says that the move is under way by this page, which step is done and which live sessions wait. It is kept true at each step. Each of those sessions is told to write nothing in `.director/` until it hears the new place.
2. `.director/` is committed in its own version control. `tools/check.py` of the version that the project worked by until now runs once more, where it is still at hand, and what it names goes into the journal: after the move the tool compares each record with the file as it was moved, so a change made before the move no longer shows.
3. `.arrf/` is added to the project's local exclude, the file `info/exclude` of its git. The old lines stay there until step 8.
4. The folder `.director/` is renamed to `.arrf/roles/director/`, and the `.git` inside it is moved up to `.arrf/.git`. Once `git rev-parse --show-toplevel` in `.arrf/` names `.arrf/`, and not before, everything is committed there with no word of a record changed. `git log --follow` then shows each file's earlier history.
5. The Director's Reports in `reports/`, told by their keys `kind` and `changes`, are moved to `.arrf/reports/`, all in one go, with their picture folders and their `archive/`. They are committed. A report that is not sent yet is left out of the commit. What else stands in `reports/` is the project's and stays. Reports that the project's version control tracks are shared: they stay unless the owner says otherwise, "Report profile" in the notes names their home, and the tools are run with `--reports reports`.
6. A role of the project's own goes to `.arrf/roles/<name>/`, its role file as `<name>.md`, and is committed. One that the project shares stays, and the sheet's "Homes" names where.
7. The project and `.arrf/` are searched for `.director` and `reports/`, and each old path that is still used is changed, in wake-ups and settings outside the project too. A file that another session holds is changed by its holder. The sheet says which version of the framework holds now.
8. What changed in the project's own files is told to the owner and committed on their yes, and a session's own working copy gets it when it next takes the main branch in. Then the old lines leave the local exclude.
9. The new `tools/check.py` runs, and the journal says what was moved from where. Each session that waits is told the new place. Then the line under "In flight" goes, and `.arrf/` is committed.

A move that was broken off goes on after the last step that "In flight" gives as done, once the files have shown that it is. `tools/check.py` names an old home that still stands and a `.git` that was not moved up. Where a new `.director/` stands beside `.arrf/`, a session wrote there meanwhile: its lines are carried to the new place, and the owner is asked before that folder goes.

## A sheet that is still one file

The sheet is split on the owner's yes, in one commit with a journal entry. A project whose folder is `.director/` does it after step 4.

1. `templates/directors-notes.md` is copied to `notes.md` beside the sheet.
2. Each line of the sheet that answers to a section of the notes moves there word for word, and takes the place of the template's line on the same question. A line that any other role acts by stays, and so does a line that fits no section of the notes.
3. An answer marked "default" takes the template's newer words, in both files. The owner hears what differs.
4. Where the board names the files read at a start, it names `notes.md` too.

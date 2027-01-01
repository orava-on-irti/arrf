---
title: Holding a task
status: stands
changes: live
---

# Holding a task

A session of any role reads this file when it takes, holds or ends a task. This file is all that a holder needs. The design behind it is in `Design/tasks.md`, which the Director reads.

The roster `roster.md` and the inbox `inbox.md` are next to the Director's Sheet, `.arrf/roles/director/sheet.md`. If the project does something differently from this page, the sheet says so under its procedures, and the sheet applies. In a project that lists its work somewhere else, the sheet says where the row and the task are.

A task's writer is whoever its `opened` key names. If the writer is gone, the Director takes the writer's place.

## Taking

1. A session takes the task that the owner or the Director gave it. A session picks a task itself only if it was told in plain words to choose one, and then it takes the first row of the roster that names no holder and no wait. A session that has no task and no such instruction asks the Director.
2. The session reads the whole task and the files that the task links to, on the branch that the row names. If the row names none, it reads them on the branch that every session starts from, which the sheet names. If the session cannot start from the task, it sends the task back to its writer with the question, and does not guess. A task whose `opened` key is empty is a draft and is not taken. The quoted words in "Why" are the owner's. The rest is the writer's interpretation of them, except where a line says that it is the owner's. If the two conflict, the holder tells the writer before building.
3. The session reads the row again. It does not take a row that names another holder. No task is taken while the roster's line "On hold" says that the project is on hold.
4. Before the work starts, the row names the holder and where the work is. If the Director gave the task, the Director writes both and the session reads them. Otherwise the session writes them.

The holder is written as the label of the session's role plus a name that a message can reach, for example "Dev, session `login-page`". A session changes only its own row, by replacing that one line, and then reads the row back. A session that cannot write to the roster, or that the sheet's standing permissions do not yet allow to write to it, tells the Director, who writes the row.

A row whose task is a single sentence has no file. The sentence is the whole task, and the holder tells the Director when it is done.

## While holding

1. A session holds only one task that is not waiting.
2. Whenever the session stops working, it replaces "Where it stands" and commits it following the project's rules for a commit: what is finished, what comes next and where the files are. This part of the task is short, and another session could continue from the file alone.
3. A task that cannot proceed gets its wait written in the row, with the date. The holder clears the wait when its cause is gone. The holder tells the Director about a wait on the owner.
4. "Why", "Done when" and "Limits" change only on the writer's word. The holder writes the change in the file, with a dated line that says whose word it was.
5. If the holder finds other work along the way, it writes one line about it in the inbox. The holder does not do that work.
6. On a work branch, the session changes no task file except its own, and never changes `tasks/index.md`, which the Director maintains.
7. A session that gives up a task before it is finished replaces "Where it stands", commits it, empties the holder field in the row and tells the Director. The row's "Work is on" stays if the holder created work there, and is emptied if it created none.

## Ending

1. The holder ticks each point as it becomes true and writes the evidence next to it in one line: what was checked, where, and at which commit. If the project has no commit to name, the evidence names the file and the time. A point that did not become true stays unticked, with the reason next to it.
2. The holder sends any leftover work to the inbox. The holder writes down what it learned, as `roles/holding-a-role.md` says, and adds to it if the writer's reply teaches it more.
3. The holder writes in the row that the task is waiting for its writer to read the evidence, with the date, and tells the writer. The holder stays in the row.
4. When the writer says that the evidence holds, the holder sets `changes: frozen` and moves the file to the `done/` folder next to it, as the last commit of the work. The writer removes the row when the work has landed.
5. If the writer says what is missing, the holder clears the wait and continues.

Until the writer has read the evidence, the task being finished is only a claim, and nothing is built on it.

---
title: Holding a task
status: stands
changes: live
---

# Holding a task

This file is looked up by a session of any role that takes, holds or ends a task. The file is all that a holder needs. The design behind it is `Design/tasks.md`, which the Director reads.

The roster `roster.md` and the inbox `inbox.md` stand beside the Director's Sheet, `.arrf/roles/director/sheet.md`. Where the project does a thing differently from this page, the sheet says so under its procedures, and the sheet holds. In a project that lists its work elsewhere, the sheet says where the row and the task stand.

A task's writer is the one whom its `opened` key names. Where the writer is gone, the Director stands in the writer's place.

## Taking

1. A session takes the task that the owner or the Director gave it. A session picks a task itself only where it was told in plain words to choose one, and then takes the first row of the roster that names no holder and no wait. A session that has no task and no such word asks the Director.
2. The session reads the whole task and the files that the task links, on the branch that the row names, or on the branch that every session starts from, which the sheet names, where the row names none. A task that it cannot start from goes back to its writer with the question, and the session does not guess. A task whose key `opened` is empty is a draft and is not taken. The quoted words in "Why" are the owner's. The rest is its writer's reading of them, except where a line says that it is the owner's. Where the two pull apart, the holder tells the writer before it builds.
3. The session reads the row again. A row that names another holder is not taken. No task is taken while the roster's line "On hold" says that the project is on hold.
4. Before the work starts, the row names the holder and where the work is. Where the Director gave the task, the Director writes both and the session reads them. Otherwise the session writes them.

The holder is written as the label of the session's role and a name that a message can reach, f.ex. "Dev, session `login-page`". A session changes its own row alone, by replacing that one line, and reads the row back. A session that cannot write the roster, or that the sheet's standing permissions do not yet let write it, tells the Director, who writes the row.

A row whose task is a sentence has no file. The sentence is the whole task, and the holder tells the Director when it is done.

## While holding

1. A session holds one task that is not waiting.
2. Whenever the session stops working, it replaces "Where it stands" and commits it by the project's rules for a commit: what is finished, what comes next and where the files are. This part of the task is short, and another session could go on from the file alone.
3. A task that cannot go on gets its wait in the row, with the day. The holder clears the wait when its cause is over. A wait on the owner is told to the Director.
4. "Why", "Done when" and "Limits" change only on the writer's word. The holder writes the change in the file, with a dated line that says whose word it was.
5. Work that the holder finds on the way is one line in the inbox. The holder does not do that work.
6. On a work branch the session changes no task file but its own, and never `tasks/index.md`, which the Director keeps.
7. A session that lets a task go before its end replaces "Where it stands", commits it, empties the holder in the row and tells the Director. The row's "Work is on" stays where the holder made work there, and is emptied where it made none.

## Ending

1. The holder ticks each point as it comes true and writes the evidence beside it in one line: what was checked, where, and at which commit. Where the project has no commit to name, the evidence names the file and the time. A point that did not come true stays unticked, with the reason beside it.
2. The holder sends what the work left over to the inbox. The holder writes down what it learned, as `roles/holding-a-role.md` says, and adds to that where the writer's answer teaches it more.
3. The holder writes in the row that the task waits for its writer to read the evidence, with the day, and tells the writer. The holder stays in the row.
4. Where the writer says that the evidence holds, the holder sets `changes: frozen` and moves the file to the folder `done/` beside it, as the last commit of the work. The writer takes the row out when the work has landed.
5. Where the writer says what is missing, the holder clears the wait and goes on.

Until the writer has read the evidence, the end is a claim, and nothing is built on it.

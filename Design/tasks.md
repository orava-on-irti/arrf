---
title: Tasks
status: stands
changes: live
---

# Tasks

A task is one piece of decided work with an end that someone other than its holder can check, written so that a session can take it up without the conversation that produced it. Work is decided when the owner, the Director or a role that leads the piece of work has said that it is to be done. The framework ships with a small task system: the rules for a task, three templates and a place for the files, all in markdown. A project makes its own list of tasks with it. A project that already lists its work elsewhere keeps its own list, and the roles work the same on either.

This file is the design, and the Director reads it. "The sheet" is the Director's Sheet, `.arrf/roles/director/sheet.md`, which holds what is settled in a project. A session that holds a task reads `roles/holding-a-task.md` and needs nothing from here.

These kinds of work are not a task.

1. Work that a session thinks of and finishes in the same sitting needs no task.
2. Work that never ends is a duty of a role and stands in its role file.
3. Work that has no end a reader can check is not yet a task.
4. Work that nobody has decided is an idea. It has one line in a list and no file.

A question for the owner is not a task either. It goes to the Director, who carries it in its report.

## What a role may expect of a task

The following holds where a project uses the task system that ships with the framework, and where it lists its work elsewhere. The last column shows one such list.

| A role expects | In the task system that ships | In an issue tracker, f.ex. |
|---|---|---|
| A name that does not change while the task lives | The file's name | The issue's number |
| A reason: what the goal gains | "Why" | The description |
| An end, in points that a reader can check | "Done when" | A checklist in the description |
| At most one holder, seen by every session before it starts work | The task's row in the roster | The one the issue is assigned to |
| What the task waits on, by name | The row | A link to the issue that blocks it |
| Where it stands, so that a new holder starts from the task alone | "Where it stands", on the branch that the row names | The newest comment |
| A record once it has ended, with the evidence or the reason | The file in `tasks/done/` or `tasks/dropped/` | The closed issue, which nobody edits |
| A listing of every task that has not ended, in order | The roster | The tracker's open issues, in the order of its board |

## The task system that ships with the framework

A task says two kinds of thing, and the system keeps them in two homes.

1. What the task is and how it ended is the same for every reader. It is kept in the project's version control, in the folder `tasks/`.
2. Who holds the task and what it waits on is true of the sessions now, and a copy of it on a branch is out of date from the day the branch is cut. It is kept in one live file that every working copy reads, the roster.

| Path | Holds | `changes` |
|---|---|---|
| `tasks/<name>.md` | One task that has not ended | `live` |
| `tasks/done/<name>.md` | One task that is done | `frozen` |
| `tasks/dropped/<name>.md` | One task that ended without being done | `frozen` |
| `tasks/index.md` | What the folder holds, and the ideas: work that is not decided, one line each | `live` |
| `.arrf/roles/director/roster.md` | The order of the tasks, who holds each, where its work is and what it waits on | `live` |

The folder `tasks/` stands at the root of the project, or where the Director's Sheet names. The roster stands in the Director's folder, outside the project's version control. A line of work on the Director's board is one task or several, and its row names them.

### A task file

A task file is a copy of `templates/task.md`. Its file name is the task's name: lowercase words joined by hyphens that name the thing that is made, f.ex. `login-page.md`.

| Part | Holds |
|---|---|
| `opened` | A key: the date the task was opened, who opened it and what they read. Empty while the task is a draft |
| `changes` | A key: `live`, and `frozen` from the task's end |
| `release` | A key, only where the project works toward releases or stages: the one that the task is due for. Empty while the task is not placed |
| The heading | The task in one sentence that stands alone in a listing |
| Why | The owner's words that the task rests on, uncut, with second thoughts and corrections; what the goal gains, in the goal's own words; what the project's design already says on the matter, as a link; who wrote the task, when, and on whose word. The task that it is part of or follows, by name |
| Done when | A list of points, each with a tick box. A point names something a reader can check: a command and its result, a file that exists, the owner's word. Where others will build on the work, or a mistake in it would cost much, a point names a checker who is neither the holder nor the writer. For a Maker's work the checker is a Reviewer |
| Limits | The files that the work cannot do without, what is not part of the task, what must not change, the files that the work changes, the time allowed, and the point at which the holder stops and reports. Each is written only where the task needs it |
| Where it stands | What is finished, what comes next and where the files are, short enough to take in at a glance. It is replaced each time and never added to |

"Done when" and "Limits" hold. Any other advice in the file is a suggestion, and how the work is done is the holder's.

A task is read whole before the work starts and again after each compaction, so the writer keeps it short and leaves out nothing that the holder would have to guess. Evidence is one line a point and links the rest. The course of the work is told by its commits and the project's log, and never in the task.

### Small work, parts and follow-ups

1. Decided work whose end fits in one sentence is a row in the roster without a file: the sentence stands in place of the name. It gets a file as soon as it needs limits, a second reader or a hand-over.
2. Steps that one holder does and lands together are points under "Done when". They are not tasks.
3. A part that another session holds, that lands by itself or that waits on something else is a task of its own. Its "Why" names the task it is part of, and a point under that task's "Done when" names the part. A part has no parts of its own.
4. A follow-up is a new task or an idea. Its "Why" names the task it follows. It is written before the first task ends, and the first task ends without waiting for it.

### The states

A task's state is read from its file, its folder and its row. No key holds it, and it is written nowhere else.

| State | Shows as |
|---|---|
| draft | The file is in `tasks/`, and `opened` is empty, whatever its row says |
| open | `opened` is filled, and the row names no holder and no wait |
| held | The row names a holder and no wait |
| waiting | The row names a wait, whoever holds the task |
| done | The file is in `tasks/done/` |
| dropped | The file is in `tasks/dropped/` |

Held says that nobody else may take the task. It does not say that someone is working on it now; the harness's list of live sessions says that. A board or a report that shows a state has read it there and says when.

### The roster

The roster is a copy of `templates/tasks-roster.md`. Its first line says whether the whole project is on hold: since when, on whose word and until what. While a hold stands, nobody takes a task.

Below it stands one row for each task that has not ended, in the order in which the tasks are to be taken. That order is the only priority. The Director sets it, and a role that leads a piece of work sets the order of its own tasks.

| Column | Holds |
|---|---|
| Task | The file's name, or the sentence of a piece of small work |
| Holder | The label of the session's role and a name that a message can reach, or "the owner" |
| Work is on | The branch or the folder where the work is. It is filled when a session takes the task, and stays when that session leaves |
| Waits on | What the task waits on, and since which day |

A draft has a row as soon as it is ready to be read, and its wait names who is to open it.

A session changes its own row alone, by replacing that one line, and reads the row back. Nobody writes the whole file from memory. A session that cannot write the roster tells the Director, who writes the row; a harness that keeps a session inside its own working copy refuses the write.

### A draft and its opening

A task is written as a draft where its writer does not decide the work, or where the task is to be read before anyone builds on it. Nobody takes a draft.

1. A task is opened by the one who decides the work: the owner, the Director, or the role that leads the piece of work. Whoever opens a task that another wrote takes it over as its writer, so the writer of an opened task is the one whom `opened` names.
2. Before the opening, the task is read against the files it names. A task that another session will carry out is read by a session that was not in the conversation, and that session says what it would have to guess.
3. The one who opens the task fills `opened` and clears the row's wait.
4. A task that its writer decides, and whose points need no second reading, is opened as it is written.

### The end, and who writes what

The holder's steps are in `roles/holding-a-task.md`. The others' are these.

1. The wording of "Why", "Done when" and "Limits" is free until the task is taken. From then on it changes only on the writer's word, and the holder writes the change in the file with a dated line.
2. Where a point names a Reviewer, the writer starts the Reviewer once the holder has handed the work back, or the Director does where the writer made the work. The writer reads the evidence in its home before a task counts as done. Where it holds, the writer says so, the holder closes the file, and the writer takes the row out when the work has landed. Where it does not hold, the writer says what is missing, and the same holder goes on.
3. Where a point stays unticked, the writer decides whether the task is done without it. In a project where one session writes, holds and ends a task, the owner sees the end on the next report.
4. A task is dropped with one dated line under "Where it stands": why it ended, where its unlanded work is, and what stands in its place. The one who drops it sets `changes: frozen`, moves the file to `tasks/dropped/` and takes the row out. A task that was written on the owner's word, or that a session holds, is dropped only on the owner's ruling or under a standing rule of the project. Any other task is dropped by its writer.
5. Where a task's writer is gone, the Director stands in the writer's place.

An ended task is never changed and never deleted. A tick that later work made untrue is marked by the one line at the record's start that `Design/records-and-live-state.md` allows. Its file keeps its name when it moves. A task that is split, or taken up again after its end, is a new file under a new name that names the old one. The move of an ended task stays inside `tasks/`, deletes nothing and needs no word of the owner's.

### Where sessions work on branches of their own

1. A task that another session will take is written where every session can read it: committed on the branch that every session starts from where there are several working copies, and saved where all share one.
2. A task that one session writes and carries out may be written on its work branch. Its row shows it to everyone meanwhile.
3. Ticks, evidence and "Where it stands" are written on the work branch and land with the work. A new holder starts from the task on the branch that the row names.
4. The closing commit is the last one of the work, so a file in `tasks/done/` on the branch that every session starts from says that the work has landed.
5. A work branch changes no task file but its own, and never `tasks/index.md`.

## The Director's part

### Starting the list

1. Where the project's work is listed is read from the project's files, or asked when work is decided beyond what the Director started with. The answer stands on the sheet.
2. Where the project keeps no list of its own and the owner has said yes to the folder, the Director makes `tasks/`, copies `templates/tasks-index.md` to `tasks/index.md` and `templates/tasks-roster.md` to `.arrf/roles/director/roster.md`. The folders for ended tasks are made when the first task moves there.
3. With the same yes the owner settles whether a session may commit a change that touches only `tasks/` without asking, and whether a session may write its own row in the roster. The answers stand on the sheet, among its standing permissions. Until the owner has said yes, the Director writes the rows.
4. It writes one task, or one row of small work, for each piece of decided work that the project already has. The rest goes to the ideas.

### Keeping the list

A session works on what it was given, so a task that nobody is given is not done. Before each report the Director reads every row, as one of the places that `Design/directors-report.md` lists under "The report and the board".

1. **Each holder** is checked against the harness's list of live sessions. The Director sends a message to a holder that is not on the list. A holder is gone when it did not answer, or when the owner closed the session. A session that is idle is not gone. The Director takes a holder that is gone out of the row and leaves "Work is on" as it is.
2. **Each wait** whose cause is over is cleared. A wait on the owner goes into the report with its question written out, unless the owner has passed that question over once, as `Design/directors-report.md` says.
3. **Each open row** that nobody was given since the last report is given, dropped, or named in the report with why it waits.
4. **Rows and files** are held against each other, and the roster is mended from the files.
5. **The ideas** are read through. The Director lets a line go where nobody will do it, except a line that the owner raised.

When a ruling is written down, the Director goes through the roster in the same sitting and changes, stops or drops each task that the ruling touches, and tells its holder. Where a session has more work ahead, the Director gives it the next task before the present one ends. What a session found and sent to the inbox becomes a task, a row of small work or an idea.

### The task breakdown

The task breakdown is the view of the project's work that the owner reads. It is made so that the owner sees the whole of the work at once and opens any piece of it in one step.

It is a table with one row for each task. A row holds the task's name as a link that opens the task's file, the role that holds the task or "nobody", how many of the task's points are open, and what the task waits on. Where a project works toward releases, the key `release` at the top of a task's file names the release that the task is due for, and the rows are grouped by it.

The Director makes the breakdown from the task files and the roster each time it is shown, and keeps no copy of it. On a report it is the table of "Where things stand". In an answer it stands wherever the owner asks how the work stands.

### Fitting the system to the project

What a role may expect of a task is fixed, as the first table says. Everything else is the Director's to fit to the project: the columns of the roster, the parts of a task file and the place of the folder.

1. Each difference is one line on the sheet, under its procedures, with its date and its reason.
2. A template that the difference changes is kept in the project, where the sheet names, and new tasks are copied from it.
3. A task that is held goes on as it was taken, unless its holder is told of the difference.

A difference that takes away one of the things in the first table is not made, and one that is not on the sheet does not hold.

### A project that lists its work elsewhere

Where the project has a list of its own, f.ex. an issue tracker or a board service, that list is the home, and neither `tasks/` nor the roster is made. The sheet's "Homes" says where that list holds each thing of the first table in this file, as the last column of that table shows. Where the list cannot say who holds a thing, f.ex. a folder of task files of the project's own, the roster is made for that alone, and for what comes next. A thing that the list cannot hold is kept in a file that the sheet names, or the owner rules that the project works without it.

A plain list, f.ex. a `TODO.md`, names the work and can hold little else. It stays the home of what is to be done, and the roster is made beside it: a row names the line that a session took, who holds it and what it waits on. A line that needs more than its sentence, f.ex. an end that can be checked, gets a file in `tasks/` once the owner has said yes to that folder, and the line then links the file. When the work has ended, the line is ticked or taken out, as the list does it. Where the list itself already says who holds a line and what it waits on, it is the roster too: the sheet's "Homes" says so, and none is made beside it.

The rules hold in any list, by the list's own means: one holder, the take before the work, the evidence at the end, and the writer's reading before a task counts as done. Where the Director cannot reach the list, the owner names who writes there for it, and the board marks as told each row that the Director did not read itself.

A project whose work is done on several machines, or by people outside its sessions, is better served by such a list, since the roster is read only on the machine that holds it.

This part is written and not tried: no project has yet kept its work in such a list with the framework.

A project changes its list on the owner's word. Each task that has not ended is carried to the new list under its own name before the old list stops, and the ended tasks stay where they are. A task stands in one list, and a project never keeps the same task in two.

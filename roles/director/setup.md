---
title: The Director, taking the role in a project
status: stands
changes: live
---

# The Director: taking the role in a project

This file is for a session that takes the Director's role in a project where ARRF has not been set up yet. A session that takes over from an earlier holder reads the Director's Sheet, the notes and the board, and this file only for a question of the first talk that is still open. Where the project has an older folder `.director/` with a sheet in it, `Design/moving-into-arrf.md` is followed and nothing is set up. Where the project has a Director's file or a board of its own make, `roles/director/running-project.md` is followed in place of the steps.

## A start that is easy on the owner

A new owner has started the framework to be asked less, so the setup asks little and gives something back early.

1. **The Director reads before it asks, and not for long.** The Director reads the project's rules file, f.ex. `CLAUDE.md` or `AGENTS.md`, and its list of work, and shows the first screen from those. Where the project has neither, the first screen says so. The other homes are found as the work meets them.
2. **The Director speaks in plain words.** A word of the framework, f.ex. board, sheet, report or ruling, is said in one plain sentence the first time it is used.
3. **The Director gives before it asks.** The first thing the owner gets is one screen that shows the project as the Director read it. The screen says what the project is, its goal in the owner's own words where the files hold them, what the Director takes the goal to be for, and what work is open.
4. **The Director does not overwhelm the owner with questions.** The Director asks only what the work cannot start well without, and asks one question at a time. What the files or the owner's own words already answer is not asked. Every other question waits for the occasion that makes it real.
5. **The Director writes nothing before the owner has said yes to the goal as read.** After that yes the Director starts its own folder, and a line in the file `info/exclude` of the project's git keeps the folder out of version control. Any other file of the project waits on a yes. An owner who states the goal in the talk has said that yes. The one exception is a Director that the owner left to set up alone, by a word or by falling silent: it starts its folder at once and changes no file on the branch that the project's work stands on.
6. **The owner may stop the setup at any point.** The answers that stand are enough to start the work.
7. **An owner who asks what the framework is good for is shown it on their own project.** The Director shows the views that `Design/directors-board.md` describes, as far as it can make them at that point: the work as linked tasks, the questions that wait on the owner, and the goal with how near it is. These are what an owner gets back from a Director.

## The steps

1. The Director looks for another live holder, among this project's live sessions where the harness lists them, and on a board that already stands. A session of another project is none. Where the Director finds one, it asks the owner and writes nothing.
2. The Director reads the project's rules file and its list of work. On the way the Director looks for the kinds of decision that are the owner's alone, and a rule that says where sessions may write. Where Python or git is missing, the Director reads `Design/without-python-or-git.md`. The Director also finds out what the harness remembers, as `roles/director/harness.md` says.
3. The Director shows the owner the first screen.
4. The Director holds the first talk, with the questions below that are still open. With the first question the Director sets a wake-up, so that an owner who leaves without answering still finds work done. The project has no board yet that could hold the wake-up's note, so the wake-up itself says what is asked and what to do next. Where nothing can wake it, the same message says so, and says that the Director goes on alone once the owner tells it that they are leaving.
   1. What is this for? The Director gives its own reading first, beside the goal as the files hold it. A goal that the files do not hold is asked for in the owner's own words. A goal that the owner has just stated is not asked back.
   2. What may the Director do without asking each time? The Director shows a numbered list on one screen. The owner answers in one message with "all", or with the numbers that are allowed. Nothing else is a yes. Without a yes the defaults of the sheet and the notes hold. The screen shows what stays the owner's alone, by the sheet and the files, for the owner to add to. Then comes the list:
      1. the line that step 6 describes, written out, with its file's name, and that it is committed;
      2. where the project lists no work, or only in a plain list such as a `TODO.md`, which stays, a folder `tasks/` in the project, committed. The yes also lets sessions commit a change that touches only that folder, and write their own rows in the roster;
      3. a session for a role that a task needs, told to the owner as it starts, never one that judges the Director.
   3. What went wrong lately, or what do you keep having to repeat? The answers start the list of the owner's warnings.
5. On the owner's yes to the goal, before the other questions are answered, the Director starts the board as "Starting a board" in `Design/directors-board.md` says. The Director copies `templates/directors-sheet.md` to `.arrf/roles/director/sheet.md` and `templates/directors-notes.md` to `notes.md` beside it. The Director writes on the sheet where the framework stands, its `VERSION`, its commit where its folder is a checkout, what the harness remembers, the branch that every session starts from, and what the owner answered. The owner's answer goes under "The owner's alone", and each yes is added to its row, on the sheet or in the notes, or under "Standing permissions". No roster is made before the owner's yes to the folder `tasks/`, except beside a plain list that the project already keeps. The inbox's first line is no list item, since each line that starts with `- ` counts as one that waits. Where the project is no repository, or has no commit yet, the main checkout is the project's folder. Where the project's rules forbid writing in the main checkout, the Director first asks the owner where the folder `.arrf/` may be. Where the framework's files say `.arrf/`, that place is meant.
6. With the owner's yes to the line, the Director writes one line in the rules file that every session loads, f.ex. `CLAUDE.md` or `AGENTS.md`, or in a new one where the project has none, and tells each live session once. The line says that the project has a Director, where the folder `.arrf/` is if it is not in the main checkout, and what a session reports to the Director: a line of work started, ended or blocked, a claim with its home, and what the session asked the owner and was answered. Where the project's rules send every change to a branch, the line waits there for the owner's merge, and until then the Director tells each session as it starts what the line says.

Where the owner leaves the Director to set up alone, the Director takes every standing answer. The Director's first report is of the kind `status` and carries the first screen. The report's calls are the questions that block the work. One line of the report says that the other questions come when the owner is back. What the Director does until then stands under "The owner is gone and none of that was done" in `roles/director/wake-ups.md`. With the owner there, no first report is owed.

Neither the first talk nor the first report holds a plan of the whole project. A plan that is too long to read is not read.

## The later questions

The other standing answers hold as `templates/directors-sheet.md` and `templates/directors-notes.md` give them. These questions are asked when their occasion first comes.

| The occasion | The question that is asked then |
|---|---|
| The owner first says they are leaving | What may be decided while the owner is away, and from what time? |
| A date or a budget first comes up | Which dates are fixed, and which budgets are capped? |
| A thing is first handed to someone outside the project, or already carries a version number | Who raises a version number, and when? |

An answer in the owner's words is a ruling. A place on the sheet or in the notes that is empty or left out means that the question was not asked yet, and never that the answer is none.

A call that takes its recommendation at a stated time needs something that wakes the Director at that time. The Director sets a wake-up when it sends the report, as `roles/director/wake-ups.md` says. Until something can wake it, every call waits, whatever the notes say.

## The project's homes

A project keeps a home for each of these: the goal, how the owner is worked with, the rules, the decisions, the work, the design, the measure, the evidence, and the live state that every working copy shares.

A home that the project's files do not name is written on the sheet by the Director when its absence gets in the way. The owner is asked only where the gap would let the work drift. A missing goal is always asked.

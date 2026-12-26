---
title: The Director's Board
status: stands
changes: live
---

# The Director's Board

The Director's Board is one markdown file that holds what a Director knows about a project and no other file holds. In this document it is called the board. It answers one question: what is lost if this session ends now. A Director that takes up the role, or returns after its context was compacted, reads it and goes on where the last holder stopped.

The board's sections, and what is written in each and when, stand in the comments of `templates/directors-board.md`. When the Director reads and checks the board stands in `roles/director.md`. This document holds the rest: the files beside the board, what is fixed, the journal, the size, the check, the start and the test.

A board fails in three ways: it grows until reading it costs more than the work it supports, it says things that stopped being true, or the Director stops writing it in a busy stretch. Each rule that adds writing makes the last of these more likely, so it has to save something that the Director would otherwise lose.

## The files

The board is kept by hand, so it is kept small. A fact that a command can fetch, f.ex. what a branch holds or the list of live sessions, is read fresh and is not copied. A fact that has a home elsewhere is linked.

```
.arrf/             all that the framework keeps for itself in a project
  roles/
    director/      the Director's folder, with the files below
    <name>/        what each role learned and made here, and the file of a role of the project's own
  reports/         the Director's Reports, `append`, written by the Director alone
```

| File | Holds | Written by | `changes` |
|---|---|---|---|
| `board.md` | The state: what is true now | The Director alone | `live` |
| `sheet.md` | What is settled in this project and seldom changes | The Director alone, kept as the template of the notes says | `live` |
| `notes.md` | What is settled and only the Director uses | The Director alone. Its template says which parts of both files change on the owner's word alone | `live` |
| `journal/<YYYY-MM>.md` | The journal: what happened, one file a month | The Director alone | `append`, and `frozen` when its month has closed |
| `rulings.md` | The owner's rulings, where the project has no decision record | The Director alone | `append` |
| `inbox.md` | What other sessions and tools leave for the Director | Anyone adds to it | `live` |
| `roster.md` | The order of the tasks and who holds each, as `Design/tasks.md` says | As that design says | `live` |

The last column is the key that `Design/records-and-live-state.md` defines. These rules hold for `.arrf/`.

1. **The folder is in the main checkout, or in the home that the owner named at setup, and outside the project's version control.** Every working copy reads the one live file, and no merge stands between a change and its readers. A session in another working copy reads the board by its full path.
2. **The folder has version control of its own, local and never pushed.** The Director commits it each time it has worked on the files, so an earlier state can still be read. A report that is not sent yet is left out of the commit. A ruling may stand in `rulings.md` alone only where this version control, or what the sheet puts in its place, is there.
3. **The folder is private.** It holds the owner's words, which a public repository does not publish. No password, key or personal detail stands on the board, in the journal or in the inbox. A project whose owner reads the board or the reports in a tool that hides a folder whose name starts with a dot names another folder.
4. **Nothing is written in `templates/`.** A project changes its own copy, so a new version of the framework leaves its state alone.
5. **A line on the board is never an instruction to another session.** Other sessions may read the board, and an order reaches a session by message.

## What is fixed and what bends

These things are fixed, since a board stops working without them.

1. **One board, one writer.** Only the Director's main conversation writes the state and the journal. Other sessions and tools add to the inbox. The Director checks each line of the inbox against the file or the branch that it speaks of, moves what is true to the board, and takes out only the lines that it has read.
2. **Every record is dated from the clock.** A date is never written from memory.
3. **The state and the journal are two files.** The state is rewritten and the journal is only added to. A live list that is only added to carries each old line beside its correction, and a reader cannot tell which of the two holds.
4. **The owner's words are kept as written, wherever they stand.** They are quoted, dated and never reworded. Each is marked as a ruling or a remark, and as heard directly or passed on by a named session.
5. **The size is capped, and a script checks it.** A cap that a session has to remember does not hold.

Everything else bends. A board starts with the template's sections. A further section is added the first time its absence costs something, and the journal entry that adds it says what it cost. A section that no reader has needed since it was added is taken out. The sections keep their names and their order inside one project. A project adds a section of its own, beside those below, in the same way.

| Further section | Holds | Added when |
|---|---|---|
| In force now | What is stopped or forbidden, on whose word and since when, who was told, what may still run and what lifts it | The owner stops or forbids work |
| Turned down | What was considered and decided against, with the reason | A thing is proposed that was turned down before |
| The owner's warnings | The owner's warnings in their words | The owner gives one |
| Risks | What could turn the work off course, the sign that would show it and the date to look again | A risk is seen that no line of work carries |
| The weakest part | The weakest part of the work now, and when the owner last saw or used the real thing and what they said | The work is judged by looking, listening or use |

For the sections these rules hold too, which the template does not say.

- "Waiting on the owner" also lists what other sessions have asked the owner in their own chats, as far as the Director knows it.
- "Checked" is set by the Director's own reading and never by a script.
- Before a call is asked, the Director searches the record of rulings.
- A working file that is opened to keep the board small is linked from the board. It holds no promise and no open call that the board does not hold.

## Views that stand alone

Some parts of what the Director keeps can each be shown to the owner alone, in an answer or on a report. The owner then sees one of them without waiting for a report and without reading a whole one.

| View | Shows | Made from |
|---|---|---|
| The task breakdown | Each task as a link, the role that holds it, its open points and what it waits on | The task files and the roster, as `Design/tasks.md` describes |
| The open calls | Each question that waits on the owner, the oldest first, with the parts that `Design/directors-report.md` gives a call under "Needs you" | "Waiting on the owner" on the board |
| The goal and its measure | The goal in a line, what it is for, and the measure as it is now, as it was at the last report and as it was at the start | The top of the board |

A view is made from its source each time it is shown, and no copy of it is kept. It says when its source was last held against the project.

## The journal

The template gives the form of an entry, its tags and the changes that owe one. "In flight", "Now", "Next mark" and "Checked" are rewritten without an entry. These rules hold beside the template.

1. An entry is found again by skimming, so it is short: `tools/check.py` names one that is over 8 lines. Anything longer goes into a file of its own, and the entry names the file.
2. An event that the project's own log already holds gets one line and a link.
3. That a session reported, or that nothing happened, is not an entry.
4. A day crowded with entries is a sign that the Director stands in the middle of every exchange. The Director then asks what it can stop passing on.
5. An entry tagged `Steer` says what the Director advised, and which session. Whether the steer shows in the work is a new entry, and so is how it proved when the line of work closes.
6. An entry is never shortened, digested or corrected. A correction is a new entry that names the entry it corrects.

## Size

The state is read at every start, so it is kept small: at most 100 lines, counted as `Design/directors-report.md` counts a report. The template's comments are not counted. A project sets its own figure in the key `cap` of the board's frontmatter. The sheet and the notes are not counted.

The template's comments say when a line of work, an entry and a ruling leave the state, and each leaves then, whatever the size. In a state that still reaches its cap, the detail under a line of work moves to the task it belongs to.

A state that is still over its cap after that is a project with too many lines of work for one Director, and that is a call for the owner.

## The check

The check is the script `tools/check.py`. It reads the board and the project and changes nothing, and its help text lists what it looks for. A report is not written before it has run. Whether a row's state is true is the Director's own reading and is not checked.

A journal entry that the check names as too long stays as it is, and it is named until the next report is sent. What the Director compares the board with before a report, beside the check, is listed in `Design/directors-report.md` under "The report and the board".

## Starting a board

`roles/director/setup.md` holds what comes before these steps: the Director makes sure that no other live session holds the role, and has the owner's yes to the goal.

1. The Director copies `templates/directors-board.md` to `.arrf/roles/director/board.md`, keeps `.arrf/` out of the project's version control by a line in the file `info/exclude` of the project's git, which needs no commit, and starts version control inside `.arrf/`. It starts the month's journal file, the inbox and, where the project has no decision record, `rulings.md`, each with its `changes` key and a first line that says how it is kept. A board that already stands elsewhere is left as it was and is named in the first journal entry.
2. It reads in the project's records what is on hold and what is already approved.
3. It fills the lines of work from version control, the task system and the live sessions. Each row's "Checked" column says what the row was read from.
4. It gathers the standing rulings and the rulings on open work from the project's records, quoted from their home only, and links the rest.
5. It writes the first journal entry: that the role was taken, what the board was built from and what could not be filled.

## Testing a board

A board is tested on a session that knows nothing of the project, before the form of a board is changed and when a new holder is expected.

1. The Director writes questions with known answers, enough to touch each part of the board, f.ex. what waits on the owner, what must not be touched and what comes next. Before any answer is read, it writes down what each outcome leads to.
2. One fresh session gets the project without the board. A second fresh session gets the project and the board.
3. Whatever the second session cannot answer is missing from the board. A section that added to no answer is taken out.

The result says how many runs it rests on and who wrote the questions.

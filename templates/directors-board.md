---
changes: live
---

# The Director's Board: <project>

<!-- This is the template. Copy it to `.director/board.md` and write in the copy only; nothing is ever written in `templates/`. -->
<!-- This file is the state: what is true now. It is rewritten in place, and the folder's own version control keeps each earlier version. -->
<!-- What happened goes to `.director/journal/<YYYY-MM>.md`, which is only added to (`changes: append`). Other sessions write to `.director/inbox.md`, never here. -->
<!-- The question this file answers: what is lost if this session ends now? A fact that a command can fetch is not kept here. -->
<!-- One fact stands in one place. No password, key or personal detail. Every time is read from the clock. -->
<!-- The state is at most 100 lines. Comments stay in the copy and are not counted. -->
<!-- The rules for the files beside this one, the journal and the cut at the cap stand in `Design/directors-board.md`. -->
<!-- A line that cannot be filled reads "not known". No placeholder is left standing, and none is filled by a guess. -->

## Holder

<!-- One holder at a time. A session that finds a live holder here asks the owner before it writes. -->

- **Held by:** <session name>, id <session id>, since <YYYY-MM-DD HH:MM>, on the owner's word: "<the owner's words>"
- **Role file:** `<path>`

## The goal

<!-- The owner's newest words, quoted from their home or from the owner's message. The Director never writes the goal itself. -->
<!-- With no goal: write "The project has no stated goal" and ask for it as the first call of the first report. -->

> "<the goal, as the owner wrote it>"
> <the owner>, <YYYY-MM-DD>, from <its home or the message>

**What it is for:** <the purpose behind those words, as the owner said yes to it, with the date>. Or: not asked yet.

**Measure:** <a figure: now, at the last report, at the start>. Or: judged by <whom>, last on <date>. Or: not measured since <date>.

## In flight

<!-- The handover note. Rewrite it when you turn to other work and before you stop. The next holder reads it first. -->

1. **Doing now:** <what>
2. **Next, in order:** <what, and why in that order>
3. **Unsure of:** <what is suspected and not shown, or nothing>

## Waiting on the owner

<!-- One entry for each open call or decision, whole enough to be answered from here. An open question stands here and nowhere else. -->
<!-- An entry leaves when the owner answers: the answer goes to "The owner's words", and the journal says where it landed. -->

- **<What is asked>** <A: one line. B: one line.> Since <date>, asked in <the report or the session>. Without an answer: <the work takes the recommendation, or it waits>. <Passed over once, or not.>

## Owed

<!-- A promise you made, a promise made to you, a thing not to touch until a named event, a fact not to tell a named session. -->
<!-- An entry leaves when it is kept or released, with a journal entry. -->

| What | To or from whom | Until |
|---|---|---|
| <the promise, the hold or the fact> | <the owner, or a session by name and id> | <the event that ends it> |

## Lines of work

<!-- The names never change, so a search follows a line across reports. A line names its branch. What the branch holds is read fresh and not kept here. -->
<!-- States: on course, slipping, blocked, on hold, not started, done. -->
<!-- "Checked" is when you last held the row against the project, and against what. A row taken from a message reads "told, not checked". -->
<!-- At most three lines under a row: the question, the measure, the stop condition. A line that is done and reported leaves the table. -->

| Line of work | Held by | State | Now | Next mark | Checked |
|---|---|---|---|---|---|
| <name> | <role, task, session id; the owner; or nobody> | <state> | <a few words> | <what is finished next> | <time, against what> |

## The owner's words

<!-- Standing rulings stay. A ruling on one line of work stands while the line is open. All rulings are in <the decision record, or `.director/rulings.md`>. -->
<!-- Never reworded. A ruling that no longer holds keeps its line and gets a line beside it: what replaced it, and when. -->

- <YYYY-MM-DD HH:MM>, <in the chat, or on which report>, <ruling or remark>, <heard, or passed on by <session>>: "<the owner's words>". Landed: <where>.

<!-- Further sections, each added the first time its absence costs something: In force now; Turned down; The owner's warnings; Risks; The weakest part. What is settled and seldom changes stands on the sheet. The journal entry that adds one says what its absence cost. -->

<!-- A journal entry, added at the end of the month's file, at most 8 lines: -->
<!-- - <YYYY-MM-DD HH:MM>. <Tag>: was <X>, now <Y>, because <why>. Landed: <where>. -->
<!-- Tags: Ruling, Call, Promise, Steer, Miss, Correction, Change. -->
<!-- An entry is owed when the holder, a state word, a call, a ruling, the goal, a promise or the sections change. Write the entry and the line above together. -->

---
title: The Director's Report
status: stands
changes: live
---

# The Director's Report

The Director's Report is one markdown file that the Director writes for the owner. In this document it is called a report. It is what the owner finds on returning to a project that worked without them. It says where the project stands, what needs the owner and what is new, at a size of two screens at most. A report with less to say is shorter. Once answered, it is the record of what the owner was shown and what they said. Where this document says "the sheet", it means the Director's Sheet, `.arrf/roles/director/sheet.md`, which holds what is settled in a project.

## The problem a report solves

Sessions that work for hours write more than the owner can read. A question, an important fact or a choice taken is buried in that output, and an owner who skims it misses them. The owner's attention is the scarcest resource a project has. The report is the tool that spends it: everything the owner has to see is collected into one new file, in pieces small enough to take in.

The report has a second reader, the Director itself. Writing a report is the Director's course check: it reads the goal again, checks every line of work against it and says what comes next. A Director that takes up the role, or returns after its context was compacted, reads the newest report at its start, in the order that `roles/director.md` gives under "The Director's rhythm".

## What a report does

1. **It asks.** A decision that is due, with its options, at a size taken in with one look. It asks only where the owner's decision is really needed, and a report with nothing worth asking asks nothing.
2. **It tells what is new.** Every change since the owner last looked that they would act on or be surprised by, and every correction of something they were told.
3. **It shows where the project stands.** The goal and its measure, each line of work with its holder and state, and what comes next.
4. **It records.** The file holds what the owner saw and what they answered.

The test of a report is the owner's return. Reading the report alone, and none of the sessions' output, the owner misses nothing they would have wanted to see.

A report is not a log, a board or a progress feed. What happened in the hours between reports stays in the chat and in the project's own log.

## Three depths of reading

A report is read from the top and the owner can stop after any depth.

| Depth | Parts | Time |
|---|---|---|
| The headline | One state word and one sentence | Five seconds |
| The first screen | Where things stand, Needs you, New since the last report | A minute or two |
| The second screen | Next, Decided without you | A few minutes |

A report orients before it asks: where the whole project stands comes first, and the calls follow it. Anything that waits on the owner is on the first screen. An owner who stops there has left nothing unanswered. A report may end after its first screen, and where nothing moved it may be its headline alone.

## What is fixed and what bends

A report follows from the project's goal. Its sections are the things the owner has to see to judge whether the project is moving toward that goal. A section that says nothing about the goal has no place in the report, and a goal that the default sections cannot show gets a section of its own.

These things are fixed, since a report stops working without them.

1. **The headline says the state and whether the owner is needed.** An owner who reads one line knows if they can leave.
2. **Everything that waits on the owner is on the first screen.** Calls stand there with an answer line, and whatever does not fit is counted there in one line.
3. **The size is capped.** The project sets the figures, and the report keeps them.
4. **A sent report never changes, and one report is open at a time.**
5. **The report says only what a record backs, and how far the record goes.** A claim that was told and not checked says so in its own line, and a correction of something the owner was told is never left out.

Everything else bends.

- **A section with nothing in it is left out.** No section is written to say that it is empty.
- **A project chooses its sections.** The sections below are the default set. A project leaves out the ones it has no use for.
- **A project adds its own sections.** F.ex. a money line where the work is funded, machine time used and what it bought, a release table for a product, an experiments table for research, a list of what is ready to be looked at, a list of branches that wait for a merge. A section of the project's own has a name, a cap on its size and a place in the order.
- **The table's columns, the state words and the unit of a forecast are the project's.**
- **The home is the project's.** The project says where its reports live and whether version control tracks them.
- **The voice is the Director's.** Directors differ, and a report reads like the one who wrote it.

The format bends between projects and holds steady inside one. A section keeps its name and its place from one report to the next, so the owner's eye finds it without reading.

The sections a project uses, their order, its figures and its home are listed in the report profile, a short list in the Director's notes for that project, `notes.md` beside the Director's Sheet. A Director drafts the profile from the goal when it takes up the role. A change to the profile is said once under "New since the last report", so the owner knows the layout moved.

## The default parts of a report

The default parts, in their default order.

| Part | Holds |
|---|---|
| Frontmatter | `kind`, `date` (read from the clock), `previous` (the report before this one), `changes` (always `append`) |
| Headline | The project's state as one word, and the bottom line as one sentence |
| Where things stand | The goal in a line, its measure, one table of the lines of work |
| Needs you | The calls that are really needed, the answer line, and one line that counts what else waits on the owner |
| New since the last report | Corrections, deviations and facts, only those that change what the owner knows |
| Next | What comes next and what it waits on, no further ahead than the owner needs to judge the course |
| Decided without you | One line a decision, each the owner's to overturn |
| Body | Only on a `closing` or a `show` report |
| Where the detail is | Links, and how the report was checked |
| Answer | Added at the end as the owner answers |

### Where things stand

The goal stands first, in a line. Under it stands the goal's measure: the figure or the fact that tells whether the project is nearer its goal. The measure is given as it is now, as it was at the last report and as it was at the start. A goal whose measure was not taken reads "not measured since <date>". Every line of work can be on course while the measure stands still, and the measure is the line that shows it.

The table has one row for each line of work and five columns.

| Column | Holds |
|---|---|
| Line of work | Its name, the same on every report, so a search follows it across reports |
| Held by | The role that holds it and the task it works on, or "nobody" |
| State | One of the state words below |
| Now | What is being done, in a few words |
| Next mark | The next thing that will be finished or decided |

The states are `on course`, `slipping`, `blocked`, `ready`, `on hold`, `not started` and `done`. A `blocked` row names what it waits on, and where that is the owner it names the call. A `ready` row is made and checked, and only the owner's yes is missing before it lands. An `on hold` row was stopped by the owner's word and names that word's date.

The table is taken in at a glance. Where it has more rows than that allows, the rows that changed are shown and the others are counted in one line.

Where the project keeps its work as tasks, the table is the task breakdown that `Design/tasks.md` describes, for the tasks that the present goal or release waits for. It stands in place of the rows, the columns and the state words above. The report then shows no state that the task files and the roster do not hold. It shows every one of those tasks. The tasks that are due later are counted in one line, which links to the list of tasks.

### Needs you

After its heading a call has these lines.

1. **Why now.** What cannot go on without the answer, and since when the call has been open.
2. **The options.** A, B and so on, one line each and the same shape, and only those that the owner could really choose. An option that is judged by reading carries its text as one quoted line.
3. **The recommendation.** On a line of its own, said as the writer's, with its reason. Where the proposal is the Director's own, the line says so.
4. **Against it.** The strongest case for another option, as its holder would put it. It is written where the choice is close or cannot be undone.
5. **Cannot be undone.** What the choice closes, or "nothing".
6. **If you don't answer.** What the Director does meanwhile: the work takes the recommendation from a stated time, or it waits. A choice that cannot be undone always waits, and so does any kind of decision that the sheet names as the owner's alone.

The answer line follows the last call. It is an example the owner can paste back, such as `1A 2B`.

Before a call is written, the Director reads the goal and the owner's earlier rulings. A question that these already answer is not asked.

One line after the answer line counts what else waits on the owner. It gives the count, the oldest date and where each thing stands. It covers these.

1. Calls that are open and not on this report.
2. Decisions that are the owner's and block nothing.
3. What other sessions have asked the owner in their own chats.
4. A call that the owner has passed over once. From then on only this line names it. The call is asked in full again only when something about it changes.

A call that crosses projects is asked in one report. The other projects' reports name that report in this line and do not ask again.

### New since the last report

"The last report" is the last one the owner is known to have seen. A report that replaces an unseen report carries that report's lines.

A line here is a correction, a deviation or a fact.

- **A correction** is something the owner was told that turned out wrong. It says what was told, what is true and what that changes for the owner. Corrections stand first.
- **A deviation** is a change against the last report in one of these: the goal, the lines of work, who holds them, a forecast, the cost, the way of working. A fault met more than once, or worked around, is a deviation in the way of working. It is written as what was, what is now and why.
- **A fact** is something learned that the owner would act on or be surprised by. It says what it was measured on, f.ex. "one run, no control". A fact that another session reported and nobody checked reads "told by <session>, not checked".

What did not change is not listed. Where nothing moved, the headline says so and the section is left out.

### Next

A line here says what comes next and what it waits on. A project whose work runs unattended adds a date to the line, and its profile says so.

A dated forecast is scored by the next `status` report as early, on time, late or void. Void means that the condition the forecast stood on did not come, f.ex. the owner put the work on hold. A forecast that came in early or late is listed under "New since the last report" with its reason. The score is read from the two reports and never from memory.

## Kinds

The kind says what occasion a report was written for and which parts it usually fills. These are the default kinds, and a project's profile may add its own.

| Kind | Occasion | Filled |
|---|---|---|
| `status` | The owner's return after work without them | Every part but the body |
| `decision` | A call that blocks the work, between two status reports | Headline, Needs you, Where the detail is |
| `closing` | The end of a task | As `status`, and a body: the work, the findings, related ideas, suggestions to continue |
| `show` | Candidates judged by looking or listening: pictures, sound, a cut, a sentence | As `decision`, and a body of the candidates before words |

A `show` report shows every candidate and marks the Director's pick. Where the candidates do not fit a markdown file, f.ex. thirty pictures or a film, the body is the link to the page that shows them, and the report records the picks.

Sometimes a call asks for the owner's judgement before anyone else's opinion has touched it, f.ex. at the first watch of a cut. The report then withholds every opinion. It names the file, its length, what is still missing from it and the questions. It says that opinions exist and follow the answer. Such a call has no recommendation and always waits.

## When a report is written

1. **For the owner's return.** A `status` report is written for the time the owner said they would be back, when the owner asks for one, or at the end of a stretch that the profile counts as an absence, f.ex. several hours. It is written even when no call is due.
2. **When a call blocks the work.** A `decision` report is written at once, and the Director goes on with whatever does not wait on the answer.
3. **Not for a short exchange.** While the owner is in the chat, the chat carries it. An open call that turns out wrong is withdrawn in the chat at once, and in the next report.
4. **Not at every stop.** A Director that other sessions wake many times a day ends its turn many times a day, and does not write a report each time. An open report is replaced only when a call, the headline or a correction changes.

## The report and the board

The board is the Director's working state. A report is the board cut down to what the owner needs.

Whatever belongs on a report is noted on the board as it happens: a call, a correction, a deviation, a decision taken, a change of state. The report is put together from the board, so nothing on it depends on the Director's memory of a long session.

A board drifts from the project. Before a report is written, the check `tools/check.py` runs, and the Director holds the board against the project's real state in these places.

1. Version control: the branches, what is merged, and the owner's own work that no commit holds.
2. The live sessions and what each one holds.
3. The project's own open lists. Where the project uses the task system that ships, that is every row of the roster, read as `Design/tasks.md` says under "Keeping the list".

A row whose line of work shows no change in these is carried over with the date it was last checked. A row that changed is checked again. A row that cannot be filled in is a line of work the Director has lost sight of, and the report says so under "New since the last report".

## One open report

A Director has at most one open report. Five reports after eight hours bury a question as well as five hundred lines of chat do.

Where a report is open and something new is due, the Director writes a new report that carries every call still open, one that the owner passed over in its one line, and names the old report in `previous`. It adds one line at the old report's start, above the headline, where it is seen at once: that the report is replaced, by which report and when. The owner answers the newest report only.

## Showing the report

1. The Director opens the report in the owner's view where its harness can, f.ex. in a file pane beside the chat.
2. The last message of the turn is the link to the report and its headline. Where the harness asks for a closing question or draws buttons, the question is the report's first call in the same words.
3. The session's name says that a report waits.

Where the harness can do none of these, the new file in the report's home is the signal. This is why a report is a file of its own and never a section added to an existing file.

## Rules of a report

1. **The first screen fits one screen.** The budget is counted in lines, since a line is what the eye meets. A heading is one line. A list item, a table row and a paragraph are one line for about every 100 characters. Blank lines and frontmatter are not counted. The default is 45 lines down to the end of "New since the last report" and 70 for the whole report. A project sets its own figures in its profile, lower where the owner reads on a narrow screen, and corrects them from reports the owner has answered. The count is made by a tool and never by hand.
2. **The owner is not overwhelmed with too many questions at once.** A call is made only where the work cannot go on, or cannot be undone, without the owner. A report with no call is a good report. Where the calls do not fit the first screen, the size wins and those that block least move to the line that counts what else waits.
3. **The Director takes only what is its own to take.** A decision that can be undone and lies inside the Director's role is taken and listed under "Decided without you". What is the owner's alone, and what needs the owner's word for the one act, f.ex. a merge, a push or a deletion, stands in `roles/director.md` under "When to ask the owner" and "The Director's limits".
4. **Options are the same shape.** Each is one line. The recommendation and its reason never sit inside an option, so no option is argued at more length than another.
5. **Nothing is chosen beforehand.** "Later" is always an answer, and so are the owner's own words.
6. **Plain words.** A branch name, a finding number or a term of the project is explained where it stands.
7. **A remark is put back as a question.** Where the Director would act on something the owner said in passing, it becomes a call.
8. **A call about a session's work is written by another session**, so that nobody judges their own work in front of the owner. Where the call is about work that the Director did itself, it says so and names who else has read that work, or says that nobody has.
9. **Only the owner's own words are the answer.** A chat message is an answer, and so is a press on a button that the harness drew for the call. A ruling passed on by another session is marked as passed on and asked back.

## Look

A report uses markdown that reads the same in a file pane, in a notes app, in a terminal and on a code host.

- Allowed: one `#` headline, a `##` heading for each part, a `###` heading for each call, bold for the option letters and the labels, one table, pictures on a `show` report.
- Not used: HTML, nested lists, a second table, footnotes.
- A state is its word. A coloured dot may stand before the word, the same dot for the same state on every report. The word carries the meaning, so a screen that shows no colour loses nothing.
- Decoration: a tasteful, limited use of ASCII and Unicode marks, such as checkmarks, icons and marks on a heading, where it makes the report easier to read. A mark that carries meaning is used the same way on every report.

The skeleton of a `status` report:

```markdown
---
kind: status
date: <YYYY-MM-DD HH:MM>
previous: <file name of the report before>
changes: append
---

# <State>: <the bottom line as one sentence>

## Where things stand

**Goal:** <the goal in a line>
**Measure:** <now>, was <at the last report>, started at <at the start>

| Line of work | Held by | State | Now | Next mark |
|---|---|---|---|---|
| <name> | <role, task> | <state> | <a few words> | <what is finished next> |

## Needs you

### 1. <The question, in plain words?>

**Why now:** <what waits on it>, open since <date>
- **A:** <one line>
- **B:** <one line>

**I recommend A.** <the reason in a line>
**Against it:** <the strongest case for B>
**Cannot be undone:** <what, or nothing>
**If you don't answer:** <the work takes A from <time>, or it waits>

**Answer by pasting,** for example: `1A`. "Later" is an answer, and so are your own words.

**Also yours, not urgent:** <count>, the oldest from <date>: <where each stands>

## New since the last report

- **Correction:** I told you <that>. True is <this>. For you it changes <what>.
- **<What>:** was <that>, now <this>, because <why>.
- **<Fact>**, <what it was measured on, or told by whom and not checked>.

## Next

1. <What comes next>, waits on <what>.

## Decided without you, yours to overturn

- <one line each>

## Where the detail is

<links, and what the board was held against, at what time>
```

## Name and home

A report is named `YYYY-MM-DD-HHMM-<kind>-<slug>.md`, its time read from the clock, so a listing by name is a listing by time. Where the project has a naming style of its own, the report follows that style.

Reports live in `.arrf/reports/`, which the project's version control does not track, or in another home that the profile names. The profile then says whether that home is tracked. A project whose repository is public, or whose main checkout no session writes in, keeps its reports untracked. Each ruling is then written into the project's decision record, and what stands there is what holds. The report stays as the evidence for it.

A `show` report's pictures sit in a folder of the same name beside it. This is the one case where a report is more than one file.

## Answering

1. The owner answers in the chat: a pasted line, their own words or a press on a button.
2. The Director reads the answer against the report. Any part outside the options is quoted and asked back.
3. The Director adds a line under `## Answer` at the report's end: the call, the owner's words as written, the time from the clock, and the file where the ruling now stands.

An answer may come in pieces, hours apart. Each piece adds its own line under `## Answer`. A report is open until every call on it has a line there, or until the report is replaced.

A sent report takes two kinds of addition and no other change: lines under `## Answer` at its end, or the line at its start that says it is replaced. A correction is a new report that names the report it corrects.

A report has no status field. Its state is read from the file, from `## Answer` and from the line that says it is replaced, and cannot drift from it. A report with no calls is closed when the next report is written, and the field `previous` of the new report names it.

## Archive

1. The 40 newest reports stand in the home.
2. When more than 40 reports stand in the home, the oldest move unchanged to `archive/<YYYY-MM>/` inside the home, whole days at a time, until about 20 are left.
3. An open report never moves.

A report is never shortened or digested. It is cited by its file name, which is unique, so a search finds it wherever it lies.

The frontmatter, the listing of reports, the size count and the move to the archive are made by tools from the files. None of them is kept by hand, since what a Director has to remember at every report is what stops being done.

A report that breaks one of the fixed things is not sent.

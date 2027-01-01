---
title: The Director, waking itself
status: stands
changes: live
---

# The Director: waking itself

Read this file when the owner says they are leaving, before the Director ends a turn while work is open and no report is certain to come, and when a wake-up wakes the Director. A wake-up is something that the Director sets up so that it gets a turn when nobody is there.

## While the owner is still there

1. Make sure there are tasks for the whole absence, which may be tens of hours. The tasks need no decision, they are written down and in order, and the first of them is started. A wake-up is worth nothing if there is no task left to do.
2. Ask the owner whether the machine will stay awake and the harness will stay open. Write the answer into the notes.
3. Start now the sessions that the absence will need, because some harnesses let the Director start a session only during one of the owner's turns.
4. Try each tool that the absence depends on before the owner leaves.
5. The owner gives permission now for whatever a wake-up needs outside the project, and for removing it again.

If nothing can wake the Director, it tells the owner, and writes it on the board, before the owner leaves.

## The owner is gone and none of that was done

The owner left without saying anything, or only said so while leaving. The owner's silence is not a reason to stop. An owner who comes back to questions and no work has been given nothing. An owner who comes back to work built on a wrong guess has to throw a branch away. If a question stays unanswered for longer than an owner at the keyboard would take, the owner is away. The Director only notices this when something wakes it, so it sets a wake-up with each question that work is waiting on.

1. The standing answers on the Director's Sheet and in the notes apply as they are.
2. The Director works on the goal as it understood it, beyond a first cheap version and as far as the goal's own words support. If it is still open what should be made, the Director researches and sketches instead of building, as `roles/director/setup.md` says. If a project rule lets the Director build only on the owner's word, that rule applies here too: the Director then prepares, for example tasks, research and the report. Otherwise the Director builds on a branch of its own, or, where there is no version control, in a new folder of its own in the project, and never on the branch that the project's work is based on. The Director does the work itself where no holder of a role for that work is working, and writes the tasks that need no decision. Until the owner has agreed to a place for tasks, these tasks go on the board.
3. Write down each guess that the work was built on, where the owner will see it first, together with what changes if the guess is wrong. Decisions that belong only to the owner stay with the owner: do nothing that is hard to undo, and nothing that leaves the project.
4. Keep each question that came up for one report, with what the Director did in its place. Don't overwhelm the owner with too many at once: ask as calls only the ones that are really needed.
5. The first line of that report says how far the work got, and never only that it is waiting.

## What can wake a Director

1. **A report.** A session or a command that the Director started gives it a turn when it ends. A detached run, whose end the harness does not see, wakes nobody, and neither does a line in the inbox: for each thing it is waiting on, the Director checks that its report ends in something that will wake the Director.
2. **A notice** that the harness sends when another session becomes idle, if the harness has one.
3. **A timer in the Director's own session**, which puts a note back into the session at a set time. The session keeps what it knows. Most such timers are lost when the session's program ends.
4. **A scheduled task** of the harness or of the machine, which starts a fresh session. Such a task survives a restart, and the fresh session knows only what is in the files.

The Director uses the first of these kinds that would notice the stall, and also sets a timer that wakes the Director if no report has arrived by then, because a run that hangs sends none. The Director finds the tools in its own list of tools and in the harness's help. The Director writes each tool into the notes by name, with the date and what it observed about it.

**If the harness has no timer of its own, the framework provides one**: `tools/wake.py`, started as a background command, for example `python <framework>/tools/wake.py 20m "<the note>"`. It ends at a given time, or when a file that it was told to watch changes, and repeats the note. Its end counts as a report. It dies with the session's program, and it is removed with the harness's own way of stopping a command. The first time, the Director tries it with a wait of a few seconds and ends its turn, because only a turn that starts by itself shows that this harness wakes. Codex is a harness that does not: there, `--then` passes the note to a command that puts a message into the session, as the tool's help shows.

If that is not enough, the Director builds one of the following, choosing the first that meets the need.

1. **A waiting command of its own**, which ends when some other fact becomes true, for example that a process has ended, or when a time limit has passed, with a clear word for each case.
2. **A program that the machine's scheduler starts.** It is a tool that others rely on, and is introduced as `roles/director/upkeep.md` says, before it is needed. The program checks one fact and a time limit, logs each run and removes itself once it has woken someone.

A fresh session that a schedule starts does not take the Director's role. It reads the board and the note, writes what it found into the inbox and tells the main session where that is. The fresh session does nothing else, and no setting is loosened so that it can run.

## Whether one is set

1. What could stall without anyone saying anything: a run, a session that owes work, a date? A call that the notes allow to take its recommendation at a stated time counts as a date.
2. What could the Director then do without the owner that it cannot do now? Updating the board based on the evidence is one such thing, and so is handing the next task to a live session or writing down a fault for its holder. If the answer is nothing, don't set a wake-up.
3. Set the time for when the awaited thing should be finished, with some time to spare. If that time is not known, the Director estimates it from how long similar work took. A session that has already been silent for longer than that is checked now.

The board lists the active wake-ups under "In flight", each with the number of times it woke and found nothing. A wake-up whose reason is gone is removed in the same turn. The Director sets wake-ups only for itself: a session with a long run is woken by its run.

## The note to itself

Write the note for a reader who remembers nothing about the day. Its first line says that the Director wrote it, when, and that it is not from the owner. The note says what was awaited, what to look at first, what to do in each case, what a hang looks like, and after what time no further wake-up is set. The note names no action that needs the owner's word. For a fresh session, the note is in a file that the board's line names.

## Woken

1. The Director reads the clock: a wake-up may arrive hours late.
2. The Director reads the board, the inbox, the files that the note names and version control. The picture in the note is out of date.
3. The Director compares the board's list of wake-ups with what the harness still holds, and sets missing ones again or strikes them from the list.
4. The Director looks for a session that is waiting for a permission or an answer, because such a session looks like one that is working. The Director lists a pending permission for the owner and never approves it.
5. The Director reads what was produced, and does not only check whether the sessions are busy.
6. The Director does what it is allowed to do without the owner, starting with the next task in the queue. If there is nothing, the Director increases the count on the board, starts nothing, nudges nobody and restarts no other holder's run.

A wake-up that finds nothing costs the owner tokens. A wake-up that finds nothing a second time is dropped, unless a run is still going within its time limit.

A wake-up ends when its reason ends. All wake-ups end when the owner says to hold, except for what the hold allows to keep running.

A wake-up grants no permission: whatever needed the owner's word before still needs it, and silence is never a yes. When a call is taken at its stated time, the authority for it is the line in the notes, which is the owner's word; the wake-up only keeps the time.

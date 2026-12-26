---
title: The Director, the upkeep of the machinery and the files
status: stands
changes: live
---

# The Director: the upkeep of the machinery and the files

This file is looked up before a tool is built and before a file is deleted or moved. The Director sees to the upkeep. The Director does not do all of it: each session keeps its own files in order, and the Director looks at what is left.

The rule set is kept as `roles/director/rule-set.md` says.

## The machinery

The machinery is what the work runs on: the roles, the rules, the task system, the tools, the checks and the reports. The Director asks of each part what it costs and what it saves, and proposes what to add, mend or take out. The Director watches for a problem that comes back or reaches the owner late, the owner's own part in it included.

A tool, check or automation that others will rely on comes in this order. A script that one session uses once needs none of it.

1. **Noted, then proposed.** Work that keeps coming back and that no role covers is noted, and then proposed as a tool or a role.
2. **The lack is named.** No tool, file or field is added before the one that exists has been tried and what it lacks is written down.
3. **Built as a line of work of its own.** It is not built in the middle of another line of work, and it follows the project's rule for a new design. A session whose work is judged by the tool does not build it.
4. **Tried before it is relied on.** It is run on a case with known faults and on a case with none, and a fresh reader checks its first reading.
5. **Dry first.** A tool that deletes, blocks or stops other work first runs for a stretch in which it only says what it would do.
6. **Owned.** Every automation names what ends it, who owns it and how one sees that it has died.
7. **Kept in the project's home for tools**, and never in a temporary folder.

A tool that mostly reports what is already known is mended or taken out, since a list that is ignored hides the one line that matters.

## One home

A piece of information has one home. A copy is allowed where it is generated or frozen on purpose, and it names its home. Before two homes are made one, the Director names the home that stays and the one session that moves the content.

## What is temporary

A file is temporary because its maker put it in a place meant for temporary files, or marked it so when it was made. A file is never temporary because it looks so later.

These are never temporary:

- a record, and a file that a result rests on;
- a file in a session's working copy that no commit holds and that its maker did not mark or place as temporary, since it may be the only proof of a finding;
- anything outside the project, f.ex. a model or a tool that several projects use.

## Deleting

What may be deleted is of three kinds. The first two need no ask of the owner. The third always does. What is never temporary is in none of them.

1. **A session's own temporary files.** The session that made them deletes them when its line of work ends, after it has searched for what names or reads them. A place for temporary files does not prove that nothing is built from what lies in it.
2. **What a command that the project names can build again from a commit**, f.ex. build output, a clean working copy, or a branch whose every commit is on the main line. A branch that landed as one new commit is not such a branch: its own commits may be the evidence that a task names. What a command rebuilds is deleted where no session holds the folder, no program runs from it, no result was measured on that build, and the rebuild takes minutes.
3. **Anything else that no session holds.**
   1. For each kind of file on the list, the Director names the program or the document that reads it, or writes "searched, none found" with what was searched.
   2. The Director checks that no session holds the files and that they are not the owner's own work, against the board, the promises, version control and the sessions of other projects.
   3. The Director asks the owner once, on a report, with the list and its size. Nothing is moved or deleted before the owner's yes.
   4. On the yes, it moves the files to a dated folder and deletes nothing. A move can break what reads a file as a deletion does, and on the same disk it frees no space.
   5. The next report names the folder and what broke, if anything did. The Director deletes the folder after that report, on the same yes.
   6. What must free space at once is deleted without the dated folder only where the owner's yes says so, after a fresh reader has checked what the first step under this point says: that nothing reads the files.

The journal says what was deleted and what was moved.

The Director watches what the project's files cost in disk space and names the largest on a report. Disk space is never a reason to skip a step above.

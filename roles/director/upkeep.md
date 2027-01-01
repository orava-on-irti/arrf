---
title: The Director, the upkeep of the machinery and the files
status: stands
changes: live
---

# The Director: the upkeep of the machinery and the files

Look up this file before you build a tool and before you delete or move a file. The Director is responsible for the upkeep, but does not do all of it: each session keeps its own files in order, and the Director looks at what is left.

The rule set is maintained as `roles/director/rule-set.md` describes.

## The machinery

The machinery is what the work runs on: the roles, the rules, the task system, the tools, the checks and the reports. For each part, the Director asks what it costs and what it saves, and proposes what to add, fix or remove. The Director watches for problems that keep coming back or that reach the owner late, including the owner's own part in them.

A tool, check or automation that others will rely on is created in the following order. A script that one session uses once needs none of these steps.

1. **Noted, then proposed.** Recurring work that no role covers is noted, and then proposed as a tool or a role.
2. **The lack is named.** Before adding a tool, file or field, try the existing one and write down what it lacks.
3. **Built as a line of work of its own.** It is not built in the middle of another line of work, and it follows the project's rule for a new design. A session whose work the tool judges does not build it.
4. **Tried before it is relied on.** Run it on a case with known faults and on a case with none, and have a fresh reader check its first reading.
5. **Dry first.** A tool that deletes, blocks or stops other work first runs for a while in a mode where it only says what it would do.
6. **Owned.** Every automation names what ends it, who owns it and how to tell that it has died.
7. **Kept in the project's home for tools**, and never in a temporary folder.

A tool that mostly reports what is already known is fixed or removed, since people ignore such a list and then miss the one line that matters.

## One home

Each piece of information has one home. A copy is allowed if it is generated or deliberately frozen, and it names its home. Before merging two homes into one, the Director names the home that stays and the one session that moves the content.

## What is temporary

A file is temporary only if its maker put it in a place meant for temporary files, or marked it as temporary when creating it. A file is never temporary because it looks temporary later.

These are never temporary:

- a record, and a file that a result rests on;
- a file in a session's working copy that no commit contains and that its maker did not mark or place as temporary, since it may be the only proof of a finding;
- anything outside the project, for example a model or a tool that several projects use.

## Deleting

There are three kinds of things that may be deleted. The first two do not require asking the owner. The third always does. None of them covers a file that is never temporary.

1. **A session's own temporary files.** The session that made them deletes them when its line of work ends, after searching for what names or reads them. A file being in a place for temporary files does not prove that nothing is built from it.
2. **What a command that the project names can rebuild from a commit**, for example build output, a clean working copy, or a branch whose every commit is on the main line. A branch that landed as a single new commit is not such a branch: its own commits may be the evidence that a task refers to. Something that a command can rebuild is deleted only if no session holds the folder, no program is running from it, no result was measured on that build, and the rebuild takes only minutes.
3. **Anything else that no session holds.**
   1. For each kind of file on the list, the Director names the program or document that reads it, or writes "searched, none found" along with what was searched.
   2. The Director checks that no session holds the files and that they are not the owner's own work, against the board, the promises, version control and the sessions of other projects.
   3. The Director asks the owner once, on a report, with the list and its size. Nothing is moved or deleted before the owner's yes.
   4. After the yes, the Director moves the files to a dated folder and deletes nothing. Moving a file can break whatever reads it, just as deleting can, and moving it on the same disk frees no space.
   5. The next report names the folder and what broke, if anything did. The Director deletes the folder after that report, on the same yes.
   6. Files that must free up space immediately are deleted without going through the dated folder only if the owner's yes says so, and only after a fresh reader has checked what the first step under this point says: that nothing reads the files. If a disk is nearly full, the Director proposes this in the request itself.

The journal records what was deleted and what was moved.

The Director keeps track of how much disk space the project's files take and names the largest ones on a report. Disk space is never a reason to skip any of the steps above.

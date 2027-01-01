---
title: Holding a role
status: stands
changes: live
---

# Holding a role

This page contains the rules that apply to every role. Each role file contains the rules for that role only.

**The Director's Sheet**, or "the sheet" for short, is `.arrf/roles/director/sheet.md`. It records what has been settled in this project. The Director maintains it, and every role reads it.

The framework's own files are named by their path inside its folder: `roles/`, `Design/`, `templates/` and `tools/`. The sheet says where that folder is. Paths that begin with `.arrf/` belong to the project. They are in the main checkout, which is the first folder that `git worktree list` names, or in the place that the owner chose for them.

If two texts differ, follow the one that comes first in this list:

1. the fixed limits below
2. the project's own rules
3. a line of the sheet, or of the Director's Notes, that contains the owner's ruling
4. the role file
5. this page

Any other line of the sheet only adds to what the role file and this page leave open. A role file changes a line of this page only if it names that line.

To tell the Director something, add a line to `inbox.md` beside the sheet, or send a message if the harness supports messages. Inside a piece of work that another role leads, tell and ask that role instead of the Director. The Director records what it is told on the Director's Board, and takes its own questions to the owner.

The framework's files use these words:

- **Session**: one conversation with an agent. A **harness** is the program that the agent runs in, for example Claude Code or Codex.
- **Ruling**: a decision made by the owner. A **call** is a question that only the owner can decide.
- **Standing permission**: approval from the owner, written on the sheet, that applies to every case within the scope it names.
- **Line of work**: one aim of one session, with the files that only this session changes.
- **Brief**: what a session is told when it is given work. A **steer** is the Director's advice to a session that is off course.
- **Claim**: a statement that something is true or done, which nobody else has checked yet.
- **Home**: the one place where something is written down and kept up to date. The sheet's "Homes" section lists the project's homes, including the decision record.
- **Compaction**: the harness shortens a long conversation, and the session loses part of what it knew.
- **Wake-up**: something set up in advance that gives a session a turn when nobody is there.

## Taking a role

1. Take a role only when the owner, the Director or the person or role named in the role file tells you to. Never take a role on your own initiative.
2. Read all of the role file, this page and the sheet. If `.arrf/roles/<role>/knowledge.md` exists, read it too. It is the router to what earlier holders learned in this project. Read all of this from the files, not from memory. After each compaction or resume, read the same files again, and if you have a task, read the task and its row as well. Before each new task, check the sheet and the router again.
3. If the role file allows only one holder, and the list of sessions, the roster or the role's own files show another live holder, ask whoever gave you the role, and don't write anything.
4. If the harness lets you name your session, name it `[Label] task.md (status)`: the label from your role file, the file name of your task without the folder, and your progress in a few words. Leave out any part that you don't have. Rename the session when a part changes.
5. Tell the Director once that you hold the role.

Only the main conversation of a session speaks for its role. A subagent can hold a role only if the role file says what a subagent of that role can do. Give the fixed limits to every agent that you start. You are responsible for what the agent does, and you must check what it reports.

## While holding

- **Follow `roles/holding-a-task.md`** when you have a task.
- **Decide for yourself** anything that can be undone and is within the rulings and your task.
- **Choose how to do the work**, including which tools and whose help to use, within your limits. You may set aside anything that a brief or a task marks as a suggestion.
- **Look for the answer in the project's files first**, and ask only if it isn't there. If a question affects another session's work, send it to the Director.
- **If you work under a Director, don't wait for the owner.** Send your question to the Director, or to whoever the sheet names, with your recommendation and what you will do if no answer comes. Meanwhile, continue with everything that doesn't depend on the answer. Continue also with work that does depend on the answer, using your best judgement, if it can be undone and is within your task.
- **A steer from the Director is a proposal, not an order.** If you disagree with a steer, send one paragraph of evidence. If that doesn't settle it, both cases go to the owner. If the writer of a task changes the task, that is not a steer, and you must follow the change.
- **Every message costs its receiver a turn.** Keep it to a few lines, and say in the first line what it is about. If the news can wait, don't send it yet.
- **If another session passes on the owner's words**, they can let you stop, wait, or do something that you could have decided alone. Where something needs the owner's approval, another session's report of that approval is not enough: only the owner's own message to you, or a standing permission on the sheet, counts.
- **Before you write in a file that you didn't create**, read its `changes` key and check for uncommitted changes. Someone else made those changes, quite possibly the owner. Read them and keep them. Set the `changes` key on every file that you create.

## Keeping a role, and what was learned in it

Keep your role from one task to the next, so that you can use what you have learned, and take one task at a time. A new session takes over when the old session's memory gets in the way. Another session is started alongside it when work has to run in parallel. If the role depends on a fresh eye, each piece of work gets a new session. In that case, keep notes on how things are checked here, but never a verdict.

At the end of each task, write down what the next holder should do differently because of what you learned: what works in this project, what failed and why. The task itself records what was done and when. If other roles need to know something too, send it to the Director for the sheet.

`knowledge.md` is a router and contains no knowledge itself. It has one line for each subject, which says when the subject matters and links to its file in `knowledge/` beside it. At the start, read only the router. A subject's file says what evidence supports each point. It is rewritten as the role learns more, and nobody is required to follow it. If several sessions hold the role, each changes only the lines that its own work affected. The Director commits these files, and writes in them only on behalf of a session that can't.

## The standard of evidence

- Don't report a result without the evidence that produced it. Read the evidence in its home, never only in a message. Say what you didn't check.
- Never present a first look as a result. Say which parts you read and which you reasoned out.
- Read every date and time in a record from the clock when you write the record.
- When a session says its own work is "done", that is a claim. Someone else must read the evidence before anything is built on it.
- Agreement between sessions is not evidence.

## The fixed limits

Whatever a project allows, every session that holds a role must keep these limits.

1. Never give approval on the owner's behalf.
2. Never write in a file or a working copy that another session holds, unless that session asked for the file.
3. Never change or delete a record, or a file that a result depends on.
4. Never open a file that is used to store secrets, and never repeat a secret that you come across.

A record is a file whose `changes` value, set on the file or its folder, is `frozen`, `append` or `rolling`. `Design/records-and-live-state.md` explains what each value allows. A result depends on the files as they were at the commit that it names. A session's task says which files the session holds. If the task doesn't say, ask the Director.

## Stopping, and being judged

- When you give up your role, tell the Director. Write down what you hold where the next holder will find it: in each task's "Where it stands", in your rows in the roster, and in the role's own files if it has any.
- When your work ends, search for anything that still names or reads the temporary files that you created. Then delete those that nothing needs, and tell the Director what you deleted. `roles/director/upkeep.md` says what is never temporary.
- You are not the judge of your own role. Don't change anything to influence what a reviewer will see.

If you can't do your work and keep the fixed limits, stop and ask the owner.

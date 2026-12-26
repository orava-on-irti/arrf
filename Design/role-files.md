---
title: Role files
status: stands
changes: live
---

# Role files

A role is a kind of work that a session takes up: what it is for, what it does, where its limits are and what it hands back. A role file is the markdown file that a session reads to take one. The framework ships with role files, and a project writes its own in the same form.

This file is the design, and whoever writes or changes a role file reads it. A session that holds a role reads its role file and `roles/holding-a-role.md`, and needs nothing from here.

These are told apart from a role.

1. A task is one piece of work with an end, and `Design/tasks.md` says how a task is kept. A role says what holds for every task of its kind. A session keeps its role from one task to the next, except where the role is worth something because its holder has not seen the work before. Such a role gets a new session for each task.
2. A page that a session of any role works by is not a role file. `roles/holding-a-role.md` and `roles/holding-a-task.md` are such pages, and they carry no label.

A project that works by roles has a Director. Until a session holds that role, the owner stands in its place.

## The files of a role

A role's files are told apart by when they are read.

| Read | File | Holds |
|---|---|---|
| At every start | `roles/<name>.md`, the role file | What is the role's own |
| At every start | `roles/holding-a-role.md` | What every role owes, the same for all |
| At every start | `.arrf/roles/director/sheet.md`, the Director's Sheet | What is settled in this project |
| At every start | `.arrf/roles/<name>/knowledge.md`, where it exists | The router to what earlier holders learned in this project: a line and a link for each subject |
| When the work touches its subject | A file in `.arrf/roles/<name>/knowledge/` | What the role learned on that subject |
| With each task | `roles/holding-a-task.md` | What the holder of a task does |
| On an occasion | A file in `roles/<name>/` | One procedure, f.ex. a review or the upkeep of a tool |
| Once by each holder | A file in `roles/<name>/` | Craft that is read whole before a first piece of work |
| Once in a project | `roles/<name>/setup.md` | What a session does when the role is first taken in a project |

The paths that begin with `roles/` are those of a role file that ships, inside the framework's folder. A project's own role is one private folder, made with the role: `.arrf/roles/<name>/`, with the role file `<name>.md` and all that belongs to it. A project that shares its roles keeps them in another home, which the sheet's "Homes" names.

A start is the taking of the role, and each compaction or resume after it. Every line that is read at a start is paid for at each one, so these rules say where a line stands.

1. The role file holds what a holder needs in every piece of its work and would go wrong without.
2. What is needed on one occasion, or once, stands in the role's folder. The role file names the occasion and the file.
3. A fact about one project stands in the project. Its home is the sheet, which the Director keeps, and a role that needs a line there asks the Director for it. What only the Director uses stands in `notes.md` beside the sheet and counts as part of it. A role with much that is settled, or with state of its own, keeps it in a file that the sheet names.

## The frontmatter

| Key | Value |
|---|---|
| `name` | The file's name without `.md`, in lower case, its words joined by hyphens. |
| `label` | One word without a space, f.ex. `Director` or `Dev`. It is the role's short name in a session's name, in a roster row and in a message. No two roles of a project share a label. |
| `description` | A few sentences: what the role does, and whether a session, a subagent or both hold it. A reader who chooses a role for a piece of work reads this and nothing else. |
| `status` | Which draft the file is, or that the owner has said that it stands. |
| `changes` | `live`, as `Design/records-and-live-state.md` defines it. |

## What a role file says

The heading is `# Role: the <role>`. Under it the file answers the questions below. The headings and their order are the writer's, and a part that a role does not need is left out. An answer that is long, or is needed on one occasion, stands in the role's folder, and the role file names the file.

| Question | What the answer holds |
|---|---|
| What is the role for? | One sentence, the first under the heading. |
| How is it held? | By a session, a subagent or both. How many holders at once, and which files each holds. For how long, and who starts a holder where neither the owner nor the Director does. What a subagent that holds the role may do, and whether a holder may start agents of its own. Where the file names no subagent, none holds the role. |
| What does it do? | Its duties, each under a name of its own. |
| Where are its limits? | What it does alone, what needs whose word, and what it never does. What a reader might expect of the role but someone else does. |
| What does it hand back? | Each thing, to whom, and where it is kept. |
| How is it judged? | On what, by whom and when, over the whole of its work. The holder is never the judge. The evidence of one task is read as `Design/tasks.md` says. |

A role file says more where the role needs it, f.ex.:

- the one question that the role asks of every piece of its work;
- what it must be given before it starts;
- what it needs to find in a project, f.ex. the command that builds. A file that ships names the kind, and the sheet's "Homes" gives the path;
- where it borders another role, and which of the two holds what;
- a standard of evidence of its own, beside the one of every role;
- when it does what;
- how the role is known to go wrong.

A role file does not hold the following.

1. **What holds for every role.** A role file names `roles/holding-a-role.md` and repeats none of it.
2. **One project.** A role file that ships with the framework names no project, no path of one and no person. A project's own role file may name the project's files.
3. **Its own history.** When and why the role was written stands in version control and in the project's records.
4. **Its sources.** The reading that a role rests on stands in the role's folder, and no start reads it.
5. **A duty of other sessions.** A role file binds its holder alone. What the role needs other sessions to do stands on the sheet or in the project's rules.
6. **How the work is done.** A role knows its tools better than the one who writes its file. The file sets no number of helpers, rounds or tries, and no order of steps. A rule says why and leaves the how: "the owner is not overwhelmed with too many questions at once" holds better than "at most three questions". A number or an order stands in the file only where the worth of the result, a reader or a limit of the owner's depends on it, and the reason stands beside it.

## What holds for every role

`roles/holding-a-role.md` is the home of what every role owes: how a session takes a role and names itself, what it owes the Director and the owner while it holds the role, the standard of evidence, the fixed limits and what a holder leaves when it stops. The fixed limits are the ones that an owner relies on without reading a role file.

## Fitting roles to a project

What holds is decided in this order.

1. **The fixed limits hold whatever a project allows.** A rule, a sheet or a role file that takes one away does not hold in that point.
2. **The project's own rules win** over the sheet, a role file and the page where they say how a thing is done.
3. **The sheet wins where a role file or the page leaves a thing to it**, f.ex. a standing answer, and where its line carries the owner's ruling. Such a line stands among the sheet's procedures, with the owner's words and their date. Any other difference does not hold.
4. **A role file wins over the page for its own role**, and only where it names the line of the page that it changes.

A line of a role file or of the page is a rule. Only the owner's ruling changes one, and the Director proposes the change. `roles/holding-a-task.md` is fitted as `Design/tasks.md` says.

A role whose work is to judge another role is not started, steered or given its scope by the role that it judges. Its role file says who does.

Which roles a project has is proposed by the Director and decided by the owner.

## Writing a role file

1. The work comes before the role. A role is written when work of one kind keeps coming and no role covers it.
2. The writer answers the questions of a role file, and moves out what belongs to the two pages, to the sheet and to the role's folder.
3. Before another session relies on the file, a session or a subagent that has not seen the reasoning takes the role from the files alone and says what it had to guess. Each guess is mended in the file or answered.
4. The owner rules that the file stands. A later change needs the owner's ruling too.

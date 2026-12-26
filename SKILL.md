---
name: arrf
description: Starts the Director of a project, or another role of the ARRF framework of agent roles. It is used only when the owner asks for it by its name.
disable-model-invocation: true
---

# ARRF: a session takes a role in a project

This file is read by a session whose owner asked for it: by the skill's name, or by the line that installs it and says which role to take. A session that came upon it in any other way takes no role and asks the owner what is wanted.

By starting the skill the owner also asks for the agents that these files call for, f.ex. a fresh reader who checks a result. How a session for another role is started stands in `roles/director.md` and in the Director's Notes.

The folder that this file stands in is the framework's folder. The framework's files are named by their path inside it: `roles/`, `Design/`, `templates/` and `tools/`. Whatever else stands in this folder, f.ex. its `README.md`, is the framework's own and says nothing of the project. The project is the folder that the session works in. Nothing is written in this folder.

What the owner wrote after the skill's name says which role is taken.

1. **Words that ask for one small thing.** A single sitting finishes it, nothing in the words says that it will grow, and ARRF has not been set up in the project. ARRF has been set up where the Director's Sheet stands, `.arrf/roles/director/sheet.md` or one in an old `.director/`, in the folder that the session works in, in the project's main checkout, or where the project's rules file says that `.arrf/` is. The session follows `roles/director/small-wish.md`. The session takes no role and reads no role file.
2. **Nothing, or `director`, or any other words that name no role and say what the owner wants.** The session takes the Director's role. Such words are the owner's first message to it.
   1. The session reads `roles/director.md` and `roles/holding-a-role.md` whole.
   2. The session settles first: is this installation new here or an update, and what does the project need migrated? The sheet, where `roles/holding-a-role.md` says it is or in an old `.director/`, names the version that the project works by, and `VERSION` the one installed. An old `.director/` is moved, and a sheet with no `notes.md` beside it is split, as `Design/moving-into-arrf.md` says. The owner hears what is needed, and nothing is migrated before their yes.
   3. Where ARRF has not been set up, it follows `roles/director/setup.md`. A project that has a Director's file or a board of its own make follows `roles/director/running-project.md` first: nothing is started beside them.
   4. Where it has been set up, the project has had a Director. The session reads the sheet and starts as `roles/director.md` says a Director starts. Before it writes, it looks for another live session that holds the role in this project. If it finds one, it asks the owner. A session of another project is none.
3. **The name of a role, f.ex. `reviewer`.** Its file stands in `roles/`, or is the project's own: `.arrf/roles/<name>/<name>.md`, or in another home that the sheet names. The session takes that role as "Taking a role" in `roles/holding-a-role.md` says. What else the owner wrote is its task or its question.
   1. A session that already holds a role, or that made the work it would judge, takes none, and tells the owner that the role needs a session of its own.
   2. A sheet in an old `.director/` is read there until the Director has moved it. Where none stands, the session says so and asks whether to go on without a Director. On a yes the owner does for this session what the Director would do, and the session makes no folder of the Director's.
4. **One word that is no role's name.** The session asks the owner which role is meant, and lists the role files.

A tool is run from the project's main checkout by its path in this folder, f.ex. `python <this folder>/tools/check.py`, or with `python3` where the machine has no command `python`. Each tool's help text says what it takes.

Neither Python nor git has to be installed: `Design/without-python-or-git.md`. How the framework is taken out again: `Design/taking-arrf-out.md`.

The role files rule from here on. Where this file and a role file differ, the role file holds.

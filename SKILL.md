---
name: arrf
description: Starts the Director of a project, or another role from the ARRF framework of agent roles. Used only when the owner asks for it by name.
disable-model-invocation: true
---

# ARRF: a session takes a role in a project

Read this file if the owner asked for it, either by the skill's name or with the installation line that says which role to take. If you found it in any other way, don't take a role. Ask the owner what they want.

By starting the skill, the owner also asks for the agents that these files call for, for example a fresh reader who checks a result. `roles/director.md` and the Director's Notes explain how to start a session for another role.

The framework's folder is the folder that contains this file. The framework's files are named by their path inside it: `roles/`, `Design/`, `templates/` and `tools/`. Anything else in this folder, such as its `README.md`, is about the framework itself and says nothing about the project. The project is the folder that the session works in. Don't write anything in the framework's folder.

The words that the owner wrote after the skill's name determine the role. If the owner wrote nothing after it, take the Director's role without asking which role is meant.

1. **Words that ask for one small thing.** This applies if the work can be finished in a single sitting, nothing in the words says that it will grow, and ARRF has not been set up in the project. ARRF has been set up if the Director's Sheet exists. Look for `.arrf/roles/director/sheet.md`, or a sheet in an old `.director/`, in the folder that the session works in, in the project's main checkout, or where the project's rules file says that `.arrf/` is. Follow `roles/director/small-wish.md`. Don't take a role or read a role file.
2. **Nothing, or `director`, or any other words that name no role and say what the owner wants.** Take the Director's role. Treat such words as the owner's first message to you.
   1. Read all of `roles/director.md` and `roles/holding-a-role.md`.
   2. First, find out whether this installation is new here or an update, and what needs to be migrated in the project. The sheet names the version that the project uses. It is in the place given by `roles/holding-a-role.md` or in an old `.director/`. `VERSION` names the installed version. Tell the owner what is needed, and don't migrate anything before they say yes. After that yes, move an old `.director/`, and split a sheet that has no `notes.md` beside it, as described in `Design/moving-into-arrf.md`. To update, follow the instructions at the top of `CHANGES.md`, starting from the sheet's version. If a new rule allows more than the old one did, follow the old one until the owner says yes.
   3. If ARRF has not been set up, follow `roles/director/setup.md`. If the project already has its own kind of Director's file or board, follow `roles/director/running-project.md` first, and don't start anything beside them.
   4. If ARRF has been set up, the project has already had a Director. Read the sheet and start as `roles/director.md` describes. Before you write anything, check whether another live session has the role in this project. If you find one, ask the owner. Ignore sessions from other projects.
3. **The name of a role, for example `reviewer`.** Its file is in `roles/`. If it is the project's own role, its file is `.arrf/roles/<name>/<name>.md` or in another home that the sheet names. Take that role as described under "Taking a role" in `roles/holding-a-role.md`. Anything else the owner wrote is your task or question. In the Director's folder, write only in the inbox and in your own row of the roster.
   1. If you already have a role, or if you made the work that you would be judging, don't take the role. Tell the owner that it needs a session of its own.
   2. If the sheet is in an old `.director/`, read it there until the Director has moved it. If there is no sheet, say so and ask whether to continue without a Director. If the owner says yes, the owner does for this session what the Director would do. Don't create a Director's folder.
4. **One word that is not the name of a role.** Ask the owner which role they mean, and list the role files.

Run tools from the project's main checkout, using their path in this folder, for example `python <this folder>/tools/check.py`. Use `python3` if the machine has no `python` command. Each tool's help text lists its arguments.

Neither Python nor git has to be installed: see `Design/without-python-or-git.md`. To remove the framework, see `Design/taking-arrf-out.md`.

From this point, follow the role files. If this file and a role file differ, follow the role file.

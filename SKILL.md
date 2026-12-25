---
name: arrf
description: Starts the Director of a project, or another role of the ARRF framework of agent roles. It is used only when the owner asks for it by its name.
disable-model-invocation: true
---

# ARRF: a session takes a role in a project

This file is read by a session whose owner started the skill by its name. A session that reads it for any other reason takes no role and asks the owner what is wanted.

The folder that this file stands in is the framework's folder. The framework's files are named by their path inside it: `roles/`, `Design/`, `templates/` and `tools/`. Whatever else stands in this folder, f.ex. its `README.md`, is the framework's own and says nothing of the project. The project is the folder that the session works in. Nothing is written in this folder.

What the owner wrote after the skill's name says which role is taken.

1. **Nothing, or `director`, or words that name no role and say what the owner wants.** The session takes the Director's role. Such words are the owner's first message to it.
   1. It reads `roles/director.md` and `roles/holding-a-role.md` whole.
   2. It looks for the sheet where `roles/holding-a-role.md` says the sheet is.
   3. Where no sheet stands, it follows `roles/director/setup.md`.
   4. Where a sheet stands, the project has had a Director. The session reads the sheet and starts as `roles/director.md` says a Director starts. Before it writes, it looks for another live holder in this project and asks the owner where it finds one. A session of another project is none.
2. **The name of a role, f.ex. `reviewer`.** Its file stands in `roles/`, or in the project's home for roles of its own, which the sheet names. The session takes that role as "Taking a role" in `roles/holding-a-role.md` says. What else the owner wrote is its task or its question.
   1. A session that already holds a role, or that made the work it would judge, takes none. It tells the owner that the role wants a session of its own.
   2. Where no sheet stands, the session says so and asks whether to go on without a Director. On a yes the owner stands in the Director's place, and the session makes no folder of the Director's.
3. **One word that is no role's name.** The session asks the owner which role is meant, and lists the role files.

A tool is run from the project's main checkout by its path in this folder, f.ex. `python <this folder>/tools/check.py`, or with `python3` where the machine has no command `python`. Each tool's help text says what it takes.

The role files rule from here on. Where this file and a role file differ, the role file holds.

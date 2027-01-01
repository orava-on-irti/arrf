---
title: Taking the framework out of a project
status: stands
changes: live
---

# Taking the framework out of a project

This page is read when the owner wants the framework out. Nothing has to be sorted or copied: the board, the rulings, the reports, the project's own roles and their history stay together in `.arrf/`, wherever the owner puts it.

1. The Director tells each live session to hand back and stop, takes down each wake-up, and commits what stands in `.arrf/`. It tells the owner in one message which calls, promises and tasks without a page are still open.
2. ARRF's section, from the heading `## ARRF` to the next heading of its level, leaves the project's rules file, and nothing else in the file is touched. A project that was set up with 0.1.0 may have one line without a heading instead. A rules file that ARRF made, and that holds nothing else, goes with it. This is one change, and it is committed on the owner's yes. Where the framework replaced a Director's file or a board of the project's own, those hold again from the same change on, and what is open and what was ruled since is carried back to them. A board that was closed gets a new line that says it holds again. Where version control is used to take the change back, the entries about it in the project's log and records stay, with a new entry beside them.
3. The owner moves `.arrf/` out of the project whole, with their own hand, and deletes it when they like. No session deletes it, since it holds records.
4. Once the folder has gone, and not before, the line `.arrf/` leaves the project's local exclude, the file `info/exclude` of its git. Until then that line keeps what is private from being committed.

`tasks/` is the project's. It stays and works as plain files, though the roster and the framework's pages that its files name are gone. The owner may delete the framework's own folder where no other project uses it.

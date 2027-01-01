---
title: Outside systems that hold a project's work, held against the eight things a role expects of a task
status: finished 2026-12-25; the frame was written 19:53 before any outside source was opened, the rest after
changes: frozen
---

# Outside systems that hold a project's work, held against the eight things a role expects of a task

Written by the Researcher for `tasks/outside-task-systems-study.md`. It says what is the case and proposes nothing.

## The hand-back

**What only the owner decides.** The study decides nothing. Three things in it are the owner's alone, and no session can settle them:

- whose account a session acts as in an outside system. Every means that was found acts with the rights of the account that made the token or gave the consent, and each means starts with a person's own sign-in or token (findings 9, 22);
- which plan the owner's system is on. In GitLab and Monday.com some of the eight things are on paid plans only (findings 6, 11, 24);
- an administrator's yes, where the system asks for one before a connector or a token works (finding 23).

**The answer.** Six systems were read in their makers' own pages: GitHub's issues and projects, Jira, Monday.com, GitLab, Linear and Trello.

1. The last column of the first table of `Design/tasks.md` does not hold as written in any of the six. It holds in part in each.
2. Three of the eight things are kept in every system only by an agreement among those who write: a name that never changes (the number changes on a move in four of the six by their pages, and in a fifth by a lead), where the task stands (a comment is edited, deleted, and followed by anyone's newer comment), and the record that nobody edits (an ended item is edited and opened again in four of the six by their pages, and no lock was found in a fifth; Jira alone can refuse the edit, by an administrator's setting).
3. "At most one holder" is kept by the system itself in Jira, in Linear and in GitLab's free tier. GitHub, Trello, Monday.com and GitLab's paid tiers take several. No system was found that refuses a second taker who writes a moment later: the later write wins (finding 8).
4. The holder that a system shows is an account, and a session is no account. Sessions that act through one owner's token are one user to the system (finding 9).
5. Every system publishes at least two means for a program (an interface, and a connector of the kind called MCP server; four of six also a command-line tool). Each needs a person's sign-in or token first, and in most an administrator can forbid or must allow it.
6. The systems differ too far for one column. Trello has no link from one card to the card that blocks it; Monday.com and GitLab sell it; the order of the open work is in a second object in GitHub.

**How sure.** That the makers' pages say this, on 2026-12-25: sure, each sentence was read on its page by me, except where a finding says otherwise. That a system does what its page says: not seen, since nothing was tried in any system. Monday.com is the weakest part: its help pages refuse a script, so those findings rest on its public schema and its marketing pages, and the rest are leads.

**The check.** A reader who is not me held five findings against their sources. What it found stands under "The check by another reader".

## The frame, written before the collecting

**The question.** For each widely used outside system in which a project keeps its work: can each of the eight things of `Design/tasks.md`, lines 28 to 35, be held there, and can a session of a harness read and write it there, by what means and with whose leave?

**The decision that turns on it.** What the framework says and ships for a project that lists its work elsewhere: the last column of the first table and the section "A project that lists its work elsewhere" of `Design/tasks.md`. The Director proposes it. The task names no day by which it falls.

**The case that raised it.** The owner asked how the framework takes outside project management systems into account, and named Monday.com, Jira and GitHub's own.

**The rival answers to what is the case.**

1. The design's column holds as written. Each of the eight things has a home in an issue tracker by the tracker's own means, and a session reads and writes each by a means that the system publishes. This is the design's answer.
2. Some of the eight are not held by the system's own means. Either the system allows more than the framework's rule does (f.ex. several assignees, a closed item that is edited or opened again), or it has no place for the thing (f.ex. a wait that is no item of the system, an order of the items). The thing is then held by an agreement among the writers or in a file.
3. The things can be held, but a session does not reach them by the owner's word alone: a plan that is paid for, an administrator's yes, a credential that a session may not handle, or a means that only some harnesses have.
4. The systems differ so far from each other that no one column describes them, and what holds for an issue tracker does not hold for a board service.

More than one of these may hold at once, each for some of the eight things or some of the systems.

**The rule by which systems are chosen.** The three that the owner named. Beside them, a system is taken where it (a) is named among the most used tools for keeping work in a public survey of developers, read at its source, (b) holds single pieces of work and is no tool for documents or chat, and (c) is of a kind that the three leave thin: a tracker inside a code host, a tracker of its own, a board service. Each kind is to have two systems where the survey gives two. A system that is taken is read in its own published documentation and nowhere else.

**The rule by which sources are chosen.** What a system's maker publishes about it: its user documentation, the documentation of its interface for programs, of its command-line tool and of its connector. A page of a third party is a lead and is not cited for what a system does. Each page is opened by me and the words that a finding rests on are read on the page. A search result's snippet and a tool's summary of a page are leads.

**What counts as held.** A thing is held "by the system's own means" where the system keeps it in a field or a state of its own and keeps the framework's rule itself, f.ex. refuses a second assignee. It is held "by agreement" where the system has a place for it and the rule is kept by those who write. It is "not held" where the system has no place for it.

**What I do not do.** I sign in to no system and try nothing in one. Every finding is therefore what a system's maker says, on the day it was read, and none is what I saw a system do.

## The framework's lines that take a task to be a file

Read 2026-12-25 in this working copy at commit `713d315`. A finding below names these lines by file and line.

| File and line | What the line takes for granted |
|---|---|
| `Design/tasks.md`:9, 24 | The roles "work the same on either", and the eight things hold in both. Stated, not shown. |
| `Design/tasks.md`:28 to 35 | The last column: one home in an issue tracker for each of the eight things. |
| `Design/tasks.md`:143 to 146 | The owner is asked where the work is listed. The two questions of step 3 are on committing `tasks/` and on writing the roster, and none is on reaching an outside list. |
| `Design/tasks.md`:150 to 156 | "Keeping the list" is told as rows of the roster: a holder is held against the harness's list of live sessions (152), and "rows and files are held against each other" (155). |
| `Design/tasks.md`:164 to 166 | The breakdown's link "opens the task's file", and the breakdown is made "from the task files and the roster". |
| `Design/tasks.md`:180 to 186 | The section that the question checks. The sheet's "Homes" says where the list holds each of the eight things. |
| `roles/holding-a-task.md`:9, 11 | The page "is all that a holder needs". For a project that lists its work elsewhere it has one sentence: the sheet "says where the row and the task stand". |
| `roles/holding-a-task.md`:17 to 24 | The take is told as a row of the roster: the first row with no holder and no wait (17), the branch that the row names (18), the line "On hold" (19), replacing one line and reading it back (22). |
| `roles/holding-a-task.md`:29 to 34 | "Where it stands" is replaced and committed (29). A change to "Why", "Done when" or "Limits" is written "in the file" (31). A work branch changes "no task file but its own" (33). |
| `roles/holding-a-task.md`:38 to 41 | A tick with its evidence names a commit (38). The end sets `changes: frozen` and moves the file to `done/` as the last commit of the work (41). |
| `roles/holding-a-role.md`:22 | A session's name holds "the name of its task's file without the folder". |
| `roles/holding-a-role.md`:52, 55 | The third fixed limit protects "a record", and a record "is a file" whose `changes` is `frozen`, `append` or `rolling`. |
| `roles/holding-a-role.md`:59 | At a stop, what a session holds is written in each task's "Where it stands" and in "its rows in the roster". |
| `roles/director.md`:17, 60, 81 | The roster stands in `.director/` (17), is among the files that the Director writes alone (60) and is read at every start (81). |
| `roles/maker.md`:42; `roles/maker/code.md`:14 | The maker hands back "the task, ticked", and "the commit that closes the task" is the last of the work. |
| `roles/reviewer.md`:24 | The reviewer reads last "the evidence beside the ticks, the task's 'Where it stands'". |
| `roles/auditor.md`:27 | The auditor reads "closed tasks" against what is there. |
| `roles/director/setup.md`:15, 26, 32, 45 | The Director reads the project's "list of work" before it asks (15, 26). "No roster is made before the owner has said where the work is listed" (32). |
| `templates/task.md`, whole; `templates/tasks-index.md`:11; `templates/tasks-roster.md`:8, 9 | The three forms are files. The index sends "a reader elsewhere" to the project's owner for who works on what. |
| `templates/directors-sheet.md`:28, 48 to 53 | The sheet has the question "Where is the project's work listed?". The comments under "Homes" name the branch, the version number and the wake-ups. None names the list of work or the eight things. |
| `Design/directors-report.md`:100, 176 | The report's table "shows no state that the task files and the roster do not hold" (100). The third place the board is held against is "the project's own open lists", told only for the task system that ships (176). |
| `Design/directors-board.md`:26, 69, 106 | The breakdown is made from "the task files and the roster" (69). |
| `Design/records-and-live-state.md`:9 to 22, 66 | A record is told by a key in a file. "The key is a statement and not a lock" (66). |
| `README.md`:19 | "a small task system that you may swap for your own". |
| `tools/cost.py`:50 to 54, 129 to 131 | The count of a start takes the roster's and the task's templates as what is read. |
| `tools/check.py`, `tools/report.py` | No line of either names a task or the roster (a search for both words finds none). |
| `SKILL.md` | No line says where the work is listed. |

## The method

**The systems, and why those.** The owner named three: Monday.com, Jira and GitHub's own. For the rest I read one public survey of developers at its source, the 2025 survey of Stack Overflow, technology part, the first chart under "Code documentation and collaboration tools" (`https://survey.stackoverflow.co/2025/technology/`, read 2026-12-25 from the figures of the chart on the page). Its question asks which collaborative work management or code documentation tools a developer used regularly in the past year. The figures: GitHub 81.1%, Jira 46.4%, GitLab 35.6%, Markdown File 34.8%, Confluence 32.8%, Azure Devops 16.6%, Notion 16.5%, Obsidian 16.1%, Google Workspace 15.2%, Miro 14.3%, Trello 13.7%, Wikis 10.4%, Asana 4.4%, Clickup 3.9%, Linear 3.7%, Microsoft Planner 2.9%, Monday.com 2.6%, Redmine 2.5%, Airtable 2.5%, YouTrack 2.4%. The figures for GitHub and GitLab are for the whole host and not for its issues.

By the rule of the frame, two systems of each kind:

| Kind | Taken | Why |
|---|---|---|
| A tracker inside a code host | GitHub (issues and projects), GitLab | The owner named the first. GitLab is the second most used of its kind in the survey. |
| A tracker of its own | Jira, Linear | The owner named the first. Linear is the next tracker of its own in the survey that holds single pieces of work and is no tool for documents, and it is built for use by programs. |
| A board service | Monday.com, Trello | The owner named the first. Trello is the most used board service in the survey. |

**What was not looked at.** Azure DevOps (16.6%), Notion (16.5%), Asana (4.4%), ClickUp (3.9%), Microsoft Planner (2.9%), Redmine (2.5%), Airtable (2.5%) and YouTrack (2.4%). Azure DevOps is the most used system that was left out: it is a third tracker inside a code host, and the rule takes two. Jira Data Center was not read, only Jira Cloud. GitLab was read in the documentation of its newest version, which serves GitLab.com; an older version on a server of one's own may lack what a finding names. Of each system I read what bears on the eight things and on a program's access, and nothing on prices beyond the lines that say which plan a thing is on.

**How the pages were read.** A short script of my own fetched each public page in memory, stripped the markup and printed the lines that matched a pattern. Nothing was saved, no account was used, and no tool that summarises a page was cited. Three agents that I started gathered leads on Jira, on Monday.com, and on Linear, Trello and GitLab; each was given the limits of the task in words. A lead is cited only where I opened its page afterwards and read the sentence there; where I did not, the finding says so. A page drawn by scripts was read through the browser pane of the harness.

**Where the method fell short.** `support.monday.com` and `developer.monday.com` answer a script with a refusal and a check for robots. I did not pass it and did not go round it. One agent read one article of that help centre by another route before the session's own check refused the route; I do not cite what it read there. Monday.com is therefore read in three places only: its public schema for programs (`https://api.monday.com/v2/get_schema?format=sdl`), its own pages on `monday.com`, and its two repositories of tools on GitHub.

**What "read at the source" means below.** Each finding ends with its sources by their short names from the list at the end, and with one of: "read at the source" (I read the sentence on the maker's page, 2026-12-25), "lead" (an agent or a search tool reported it and I did not read it on the page), or "my reading" (it follows from findings above and from the framework's files, and no page says it). Every source was read on 2026-12-25.

## The findings

Each finding names the line of the framework that it bears on. The eight things are taken in the order of `Design/tasks.md`:28 to 35.

### 1. A name that does not change

**Finding 1. The number that a system gives an item changes when the item moves to another project, team or board: in four of the six by their pages, and in a fifth by a lead.** Jira: "When you move an work item to a different project or rename a project, the work item keys change", and the old key still leads to the item. Linear: "When you move an issue to a new team, we generate a new issue ID and unique URL for the issue. Old URLs will still work and redirect". GitLab: "When you move an issue, it's closed and copied to the target project", so the work goes on in a new issue. Trello: the card's number is "Only unique to the board, and subject to change as the card moves"; a second, longer `id` and an 8-character short link exist, and no page that I read says whether they survive a move. GitHub: on a transfer "The original URL redirects to the new issue's URL"; the page does not say that the number is kept. Monday.com: the schema gives an item one `id`, "The item's unique identifier"; that the id changes on a move to another board is a lead. Within one project and without a move, no page says that a number changes. Sources: JI-keys, LN-create, GL-manage, TR-objects, GH-transfer, MO-schema. Read at the source, but for the Monday.com lead. Bears on `Design/tasks.md`:28, and on `roles/holding-a-role.md`:22, where a session's name holds the task's name.

**Finding 2. The name that people read, the title, is changed by anyone who may edit the item.** GitHub: "Edit anyone's issue titles and bodies" from the role Moderate up, and "Issue owners and users with push access or Triage role can edit an issue". Jira: "Browse projects and Edit issues project permission". The number is the only part of a name that the system keeps from a writer. Sources: GH-roles, GH-rest-issues, JI-rest. Read at the source. Bears on `Design/tasks.md`:28.

### 2. A reason

**Finding 3. Every system has a description on an item, and a program can write it; it is one field that is replaced whole.** GitHub: the `body` of an issue. Jira: the description, in Atlassian's own document format in the newest interface. GitLab: "The description of an issue. Limited to 1,048,576 characters." Linear: an issue is "required to have a title and a status", so a description is not required. Trello: "The description for the card. Up to 16384 chars." Monday.com: `description: ItemDescription`, written by `set_item_description_content`, which "replaces the existing content of the item's description". Earlier states of a description are kept in GitHub (edit history, which a user with write access can delete from), in GitLab ("You can see changes to the description listed in the history") and in Linear ("view and restore earlier versions of the description"). Sources: GH-rest-issues, GH-edits, JI-rest, GL-api-issues, GL-discussions, LN-create, TR-objects, MO-schema. Read at the source. Bears on `Design/tasks.md`:29, and on `roles/holding-a-task.md`:31, by which a change to "Why", "Done when" or "Limits" is written with who and when: no system marks which part of a description changed, and three of six keep earlier states.

### 3. An end, in points that a reader can check

**Finding 4. A checklist inside the description exists in GitHub, GitLab, Linear and Jira, and a program ticks a point there by writing the whole description again.** GitHub: "the progress of an issue's tasklist appears in various places on GitHub, such as a repository's list of issues"; no call that ticks one box was found, and the body is replaced whole. GitLab: "You can add task lists anywhere Markdown is supported", and the interface for programs returns `"task_status": "10 of 15 tasks completed"`. Linear: "Checklist: Type `[]`"; a call that ticks one point and a count of ticked points were not found by an agent's search of four pages. Jira: the editor has an "Action item"; whether a program can tick one is a lead that conflicts with itself, and I did not read it. Sources: GH-tasklists, GL-markdown, GL-api-issues, LN-editor, JI-shortcuts. Read at the source, but for the two leads named. Bears on `Design/tasks.md`:30, and on `roles/holding-a-task.md`:38, where a tick carries a line of evidence: two writers who tick in the same minute each write the whole text, and the later one wins. GitLab alone names a guard: with `lock_version`, "requests that change the title or description return 409 Conflict". It came with version 19.7, it is left out at will ("If not provided, the update is applied without this check"), and "Label and state changes in the same request might already be applied."

**Finding 5. Trello and Monday.com hold the points outside the description, each as a thing of its own.** Trello: "Each item in a checklist can be checked to mark it as complete", a program ticks one item (`PUT /cards/{id}/checkItem/{idCheckItem}`), and the card carries the count (`checkItemsChecked`). Monday.com: an item has `subitems`, each an item of its own. GitHub (sub-issues, "up to 100 sub-issues per parent issue"), GitLab (child tasks), Jira (subtasks) and Linear (sub-issues) have child items too; in Linear "When the last open sub-issue closes, Linear completes the parent". Sources: TR-checklists, TR-rest-cards, MO-schema, GH-subissues, LN-sub. Read at the source; GitLab's tasks and Jira's subtasks are leads. Bears on `Design/tasks.md`:30: the column names one home for the points, and each system has two.

### 4. At most one holder, seen by every session before it starts work

**Finding 6. GitHub, Trello and Monday.com take several holders on one item, and GitLab does on its paid tiers.** GitHub: "Both issues and pull requests support up to 10 assignees", and the call for programs "Adds up to 10 assignees to an issue. Users already assigned to an issue are not replaced." Who can be assigned is narrowed to the writer, those who commented, users with write permission and members of the organisation with read permission (the checker's reading of the same page). Trello: `idMembers` is "An array of member IDs that are on this card". Monday.com: the value of a people column is `persons_and_teams: [PeopleEntity!]`, "The people and teams assigned to the item"; that a column can be limited to one person is a lead. GitLab: "Multiple assignees for issues", "Tier: Premium, Ultimate". Sources: GH-assign, GH-rest-assignees, TR-objects, MO-schema, GL-multi. Read at the source. Bears on `Design/tasks.md`:31 and 182 ("The rules hold in any list, by the list's own means: one holder"): in these systems "at most one" is not kept by the list's own means.

**Finding 7. Jira, Linear and GitLab's free tier keep one holder themselves.** Linear: "Issues in Linear are assigned to a single person at a time". Jira: the call "Assigns an issue to a user", and no page was found that says an item takes more than one. GitLab: `assignee_id`, "The ID of the user to assign the issue to. Only appears on GitLab Free", beside `assignee_ids`, "Premium and Ultimate only"; "Users on GitLab Free can assign one user to an issue" (the checker's reading of GL-multi). Sources: LN-assign, JI-rest, GL-api-issues, GL-multi. Read at the source. Bears on `Design/tasks.md`:31.

**Finding 8. No system was found in which the first of two takers wins.** GitHub documents a condition for reading only ("conditional GET requests"), and none for a write was found on the pages for assignees, issues and best practices. Jira: the call that assigns lists no condition; an agent that read the whole description of the interface found no condition on it. GitLab: "The lock_version protects only the title and description ... changes to other attributes, like labels or assignees, don't cause conflicts." Monday.com: the schema names a `revision` "Used for optimistic concurrency control" for the definition of a column, and none for the value of an item. Linear and Trello: none found by an agent on the pages it read. A second writer therefore replaces or joins the first, and neither is told. Sources: GH-rest-best, GH-rest-assignees, JI-rest, GL-api-issues, MO-schema. Read at the source for GitHub, GitLab and Monday.com; Jira's whole interface, Linear and Trello are leads, and "none exists" means none was found by these searches. Bears on `roles/holding-a-task.md`:22, by which a session replaces one line and reads it back: the reading back is the only guard in a tracker too, and it does not show a taker who writes after the reading.

**Finding 9. The holder that a system shows is an account of that system, and a session is none.** GitHub assigns "other GitHub users", and "Only users with push access can add assignees". Jira: "Browse Projects and Assign Issues project permission", and an assignee must hold the permission to be assigned (a lead). Trello: "A person must be a member of a board in order to add them to a card." Linear: "Issues in public teams can be assigned to any workspace member". Monday.com: the id of "a person or a team". The framework's holder is "the label of the session's role and a name that a message can reach" (`templates/tasks-roster.md`:14), and the Director holds each holder "against the harness's list of live sessions" (`Design/tasks.md`:152). Sessions that write through one person's token are that one person to the system, so the field shows the owner whichever session holds the task, and two sessions cannot be told apart by it. My reading, from the pages named. Sources: GH-assign, GH-rest-assignees, JI-rest, TR-member, LN-assign, MO-schema. Bears on `Design/tasks.md`:31 and 152, and on `roles/holding-a-task.md`:17 to 24. No file of the framework says what stands in the tracker's field for the holder when the holder is a session.

**Finding 10. Four systems have an account of a kind for an agent, and each is the maker's own agent or an app that an administrator installs.** GitHub: "You may also be able to assign Copilot to an issue". Linear: "Assigning an issue to your app now sets it as the `delegate`, not the `assignee`", and "admin permissions are required to complete the installation", and the app needs the scope `app:assignable`; "agents installed in your workspace do not count as billable users". Jira: "Add an agent to the assignee field", said of Atlassian's own agents. Monday.com: the schema's kinds of assignee are `agent` ("Represents an AI agent"), `person` and `team`. GitLab: a service account can be assigned, on its paid tiers (a lead). No page says that a session of an outside harness can be such an account without an app being made and installed. Sources: GH-assign, LN-agents, JI-rovo, MO-schema. Read at the source, but for GitLab. No file of the framework speaks of it.

### 5. What the task waits on, by name

**Finding 11. A link from an item to the item that blocks it exists in GitHub, Jira and Linear; GitLab and Monday.com have it on paid plans; Trello has none.** GitHub: "Issue dependencies let you define issues that are blocked by, or blocking, other work." Jira: the link types "is blocked by" and "blocks", and "Work item link types can be configured by Jira admins. If an admin deletes a link type, it won't be available to use." Linear: "You can mark issues as blocked, blocking, related, and duplicate", and "Once the blocking issue has been resolved, the relationship moves under Related." GitLab: "Blocked items", "Tier: Premium, Ultimate", a mark on that section of the page, while a link of the kind "relates to" is on the free tier; its connector says "The blocks and blocked_by types require GitLab Premium or Ultimate." Monday.com: its price page lists "dynamic dependencies between tasks" among the things of a paid plan, the Pro plan by an agent's reading of the same page (I read the line, and not which plan's card it stands in), and the schema has a dependency column. Trello: "Trello doesn't have a built-in task dependency management, but you can use such elements as checklists and link attachments". Sources: GH-deps, JI-links, LN-property, GL-linked, GL-mcp-tools, MO-pricing, MO-schema, TR-deps. Read at the source. Bears on `Design/tasks.md`:32.

**Finding 12. A wait on something that is no item has no field of its own in any of the six.** The framework's roster holds "Waits on: what, and since which day", and waits on the owner, on a reading or on a measurement stand there (`templates/tasks-roster.md`:15; `Design/tasks.md`:153, "A wait on the owner goes into the report"). The links of finding 11 join two items. What comes nearest: Jira's flag ("You can flag a work item to indicate that it's important or blocked", with a comment as its reason, the comment being a lead), a label, a status of the system, or a field of free text (GitHub: issue fields of type text, defined by an organisation or a user; Jira: custom fields that an administrator makes, a lead). My reading. Sources: JI-flag, GH-fields. Bears on `Design/tasks.md`:32: the column says "A link to the issue that blocks it" and covers the waits that are tasks.

### 6. Where it stands

**Finding 13. Every system has comments that a program reads and writes, and no system keeps a comment as it was written.** GitHub: comments are listed "ordered by ascending ID"; "Edit anyone's comments on issues" from the role Moderate up; a comment's edits are kept and "Comment authors and anyone with write access to a repository can delete sensitive information from a comment's edit history." Jira: "Edit all comments project permission to update any comment or Edit own comments", and the same for deleting. GitLab: "You can edit your own comment at any time. Anyone with the Maintainer or Owner role can also edit a comment made by someone else." Trello: "it's not possible to edit comments made by another user, board admins can delete comments made by any non-admins on their boards. Deleting a comment is permanent." Linear: the author edits and deletes a comment. Monday.com: `edit_update` and `delete_update`. Sources: GH-rest-comments, GH-roles, GH-edits, JI-rest-comments, GL-discussions, TR-comments, LN-comments, MO-schema. Read at the source. Bears on `Design/tasks.md`:33.

**Finding 14. "The newest comment" is whatever was written last by anyone.** A person's question, a bot's note and a link from another item all become the newest entry, and the system has no mark for the one comment that says where the task stands. Where it stands also has other homes in the same system: a status of the item (GitHub: "Backlog", "Todo", "In progress", "In review" for an open issue, in public preview; Linear: "Backlog > Todo > In Progress > Done > Canceled"; Jira: the status of the workflow; Monday.com: a status column), and the column of a board. GitHub has a further place in public preview, the artifacts of an issue, "a durable place to keep plans, research, decisions", where "Editing an artifact creates a version in its history" and "Deleting an artifact is permanent and also deletes its version history." My reading, from the pages named. Sources: GH-status, GH-artifacts, LN-property. Bears on `Design/tasks.md`:33, and on `roles/holding-a-task.md`:29, where "Where it stands" is one section that is replaced: a tracker has several places for it, and the column names one.

### 7. A record once it has ended

**Finding 15. An ended item is edited and opened again in GitHub, GitLab, Linear and Trello, and no lock of one was found in Monday.com; the system keeps no difference between an open and an ended item for a writer.** GitHub: the table of roles gives "Close, reopen, and assign all issues and pull requests" from Triage up and "Edit anyone's issue titles and bodies" from Moderate up, and names no difference between an open and a closed issue; "an issue's author can close or reopen it with read access to the repository"; "Choosing a status for open issues reopens a closed issue." GitLab: "The issue is marked as closed but is not deleted", and "A reopened issue is no different from any other open issue." Linear: "You can re-open an auto-closed issue anytime by changing its status", and an archived issue is restored "to edit" it. Trello: an archived card can be sent "back to the board at any time". Monday.com: the schema has `archive_item` and the states active, archived and deleted, and no lock of an item that is done was found (a lead, since its help pages were not read). Sources: GH-roles, GH-status, GL-manage, LN-archive, TR-archive, MO-schema. Read at the source, but for Monday.com. Bears on `Design/tasks.md`:34, whose column says "The closed issue, which nobody edits": in these systems that holds by agreement alone. `research/task-system.md` had this from memory; it is now read. Bears also on `roles/holding-a-role.md`:52 and 55, where a record is a file with a key.

**Finding 16. Jira alone can refuse an edit of an ended item, by a setting that an administrator makes and can take away.** "To disable editing when a work item is on a particular status. Often used on a final status": the property `jira.issue.editable` with the value `false`. A knowledge base page says "Jira does not allow for editing closed work items as they cannot be edited by default", and that removing the property from the workflow allows the edit; the page's own steps tie this to the property on a status of the workflow ("The status name may be different than 'Closed'", the checker's reading), so it holds where the workflow carries the property and not for an ended item as such. Which workflows carry it from the start, and whether a team-managed space does, the pages do not say. The page of the properties warns that some of them "may cause bugs". Who may add the property: the page names site admins first for both kinds of space, and further kinds of administrator that I did not note. The item can still be opened again: "Work items which are closed can be reopened", said of the status "Closed" that comes with Jira; statuses can be changed, so this too is a matter of the workflow. An archived item "can no longer be edited", and "You can restore an archived work item"; the call that archives asks the right "Jira admin or site admin". On Jira's free plan, "everyone with access to Jira is an admin for all Jira spaces". Sources: JI-wfprop, JI-kb-closed, JI-wfprop-add, JI-status, JI-archive, JI-rest, JI-free. Read at the source. Bears on `Design/tasks.md`:34 and 182. The same pattern as `Design/records-and-live-state.md`:66 ("The key is a statement and not a lock"), with the difference that Jira's is a lock that an administrator holds.

**Finding 17. An ended item can be deleted for good, and who may do so differs.** GitHub: "People with admin permissions in a repository can permanently delete an issue". Jira: "Browse projects and Delete issues project permission". GitLab: "Users who have the Planner or Owner role can delete any issue. Other project members can delete the issues they authored." Linear: a deleted issue stays "for 30 days, after which they'll be permanently removed". Trello: "Deleting a card is permanent, and deleted cards can't be restored." Monday.com: `delete_item`. Sources: GH-delete, JI-rest, GL-api-issues, LN-archive, TR-archive, MO-schema. Read at the source. Bears on `roles/holding-a-role.md`:52: the third fixed limit binds a session, and nothing in a system binds its other users.

**Finding 18. An item ends without anyone ending it, when a change of code is merged.** GitHub: "When you merge a linked pull request into the default branch of a repository, its linked issue is automatically closed", and words in a commit message close an issue too; in a project, "When issues or pull requests in your project are closed, their status is set to Done" is switched on from the start. GitLab: issues named in the text are closed when "The commit or merge request is merged into the default branch", unless the project clears "Auto-close referenced issues on default branch". Linear: the issue moves to the status set for "On PR or commit merge". Jira: a workflow trigger or an automation can do the same (a lead). Sources: GH-linkpr, GH-close, GH-proj-auto, GL-manage, LN-github. Read at the source for GitHub and GitLab; Linear and Jira are leads. Bears on `roles/holding-a-task.md`:38 to 41 and on `Design/tasks.md`:182 ("the evidence at the end, and the writer's reading before a task counts as done"): the system's "closed" can come before the ticks, the evidence and the reading.

**Finding 19. Four systems tell an end that was reached from an end that was given up.** GitHub: closed as "completed", "not planned" or "duplicate". Jira: resolutions, f.ex. "Won't do" ("This work item won't be actioned"). Linear: "Completed: Done" and "Canceled: Canceled, Could not reproduce, Won't Fix", and a reserved "Duplicate". Monday.com: the labels of a status column, which the board's maker chooses (a lead). GitLab has open and closed, and a "Status" on paid tiers that I did not read. Trello has "Whether the status of the card is complete" and "closed (archived)", and no state for given up. Sources: GH-rest-issues, GH-status, JI-status, LN-property, TR-objects. Read at the source, but for Monday.com and GitLab's status. Bears on `Design/tasks.md`:34 (`tasks/done/` and `tasks/dropped/`).

### 8. A listing of every task that has not ended, in order

**Finding 20. An order set by hand exists in every system, and in GitHub it is not in the issues but in a second object.** GitHub's list of issues sorts by created, updated, comments and reactions, and no order set by hand was found for it. The order is in a project: "Reordering rows: You can change the order of rows", and for a program `updateProjectV2ItemPosition`, "where the position represents the priority of an item"; a board that is sorted cannot be ordered by hand. A project is reached with another right than an issue: "a token that has the `read:project` scope (for queries) or `project` scope", and "Editing issues' projects requires authorization with the project scope." Jira: "Jira automatically creates a custom field called Rank", read with "ORDER BY Rank ASC" and set by a call that "Moves (ranks) issues before or after a given issue. At most 50 issues may be ranked at once." GitLab: "Each issue is assigned a relative order value", set by `PUT /projects/:id/issues/:issue_iid/reorder` and read with `order_by` `relative_position`. Linear: ordering by "Manual" in most list views; a field for it in the interface for programs was not found by an agent. Trello: `pos`, "Position of the card in the list". Monday.com: `change_item_position`, "Change an item's position." Sources: GH-search, GH-proj-table, GH-graphql, GH-proj-api, GH-cli, JI-rank, JI-rest-agile, GL-sort, GL-api-issues, LN-display, TR-objects, MO-schema. Read at the source, but for Linear's interface. Bears on `Design/tasks.md`:35: the column says "the tracker's open issues, in the order of its board", and in GitHub the board is another object with another right; an issue that nobody put into the project is in no order.

## How a session reaches each system, and with whose leave

**Finding 21. Each system publishes an interface for programs and a connector; four have a command-line tool of the maker.**

| System | Interface | Command-line tool | Connector (MCP server) |
|---|---|---|---|
| GitHub | REST and GraphQL | `gh`, with `gh issue` (close, comment, create, edit, list, reopen and more) and `gh project` | Hosted by GitHub; sign-in by OAuth or a token; the default tools cover issues, and `projects` is a set that is switched on apart; a read-only mode |
| Jira | REST | `acli`, with work item commands (assign, comment, create, edit, link, search, transition and more); "we plan to deprecate it", and another tool is "now Atlassian's recommended CLI" | `https://mcp.atlassian.com/v2/mcp`; OAuth 2.1; tools to create, edit, transition, comment and link; deleting is "Disabled by default; requires admin enablement" |
| Monday.com | GraphQL | `mcli`, "A command-line interface for monday.com's GraphQL API" | `https://mcp.monday.com/mcp` with OAuth, or a local server with a token and a `--read-only` mode |
| GitLab | REST and GraphQL | `glab`, with `glab issue` (close, note, reopen, update and more) | `https://<host>/api/v4/mcp`; "Status: Generally available", "Tier: Free, Premium, Ultimate"; OAuth with the `mcp` scope or a fine-grained token |
| Linear | GraphQL | None of the maker's was found by an agent's search; an importer alone | `https://mcp.linear.app/mcp`, and `/mcp/readonly`, "which only ever exposes read tools"; OAuth 2.1, or "a bearer token or Linear API key" |
| Trello | REST | None of its own; Atlassian's general tool lists Trello (a lead) | `https://mcp.trello.com/v1`; OAuth 2.0; "A Trello account on any plan"; it "cannot permanently delete" |

Sources: GH-cli, GH-mcp, JI-acli, JI-acli-cmds, JI-mcp-start, JI-mcp-tools, MO-mcli, MO-mcp, GL-cli, GL-mcp, LN-mcp, TR-mcp. Read at the source, but for the two cells marked. Bears on `Design/tasks.md`:182 ("Where the Director cannot reach the list, the owner names who writes there for it"): a means exists for each of the six. No file of the framework names a means.

**Finding 22. Every means starts with an act of a person, and acts afterwards with that person's rights.** A token is made by a signed-in person in the settings of their account (GitHub, Jira, GitLab, Linear, Monday.com, Trello), or a person passes a consent screen in a browser (the connectors). Jira: "every action respects the authenticated user's existing access controls and permissions". Monday.com: "Your AI tool can only access what your monday.com account permissions allow." Trello: a token "can be used to read and write for your entire Trello account", and making a key needs a Power-Up first: "For generating an API key, you first need to have created a Trello Power-Up." Tokens run out: Jira, "Token expiration is 1 to 365 days"; GitLab, "If you do not enter a date, the expiry date is set to 365 days from today"; Trello, "1hour, 1day, 30days, never". Tokens can be narrowed: GitHub (fine-grained, "Issues" for a repository, write), Jira ("You can create an API token with or without scopes"), Linear ("Read, Write, Admin, Create and update issues, Create comments", and "specific teams"), Trello ("read, write, account"). Sources: JI-mcp-auth, MO-mcp-page, TR-api-intro, TR-auth, JI-token, GL-pat, LN-api, GH-rest-assignees. Read at the source. Bears on `Design/tasks.md`:143 to 146: the two questions that the Director asks the owner at the start are on committing `tasks/` and on writing the roster, and none is on a token, on its reach or on its end. `roles/holding-a-role.md`:53 forbids opening a file kept for secrets; no file says how a session comes to a credential for the list.

**Finding 23. In most systems an administrator can forbid the means, or must allow it first.** GitHub, for an organisation: fine-grained tokens "Require administrator approval ... This is the default value", and "When you create a new organization, OAuth app access restrictions are enabled by default." Jira: a token for the connector works "if enabled by your organization admin". Monday.com: "Admins must install the monday MCP app from the monday marketplace to enable access" on one page; another page of the maker says it comes installed (a lead, and the two disagree). GitLab: "Allow access to the MCP server: On GitLab.com, for the top-level group." Linear: "Admins can choose whether or not Members can create their own API keys". Trello: "Organization admins can manage how Trello MCP is used". An owner who is the only user of a personal account is that administrator; in a firm's system the owner may not be. Sources: GH-pat-policy, GH-oauth-restrict, JI-mcp-auth, MO-mcp-page, GL-mcp, LN-api, TR-mcp. Read at the source. Bears on `Design/tasks.md`:182. No file of the framework speaks of an administrator who is not the owner.

**Finding 24. Plans and limits that bear on a session's use.** GitLab's free tier lacks several assignees and blocking links (findings 6, 11). Monday.com's free plan has "Up to 2 seats" and "Up to 3 boards", and dependencies are on a paid plan (finding 11). Linear's free plan has "250 issues" and "2 teams", with "API and webhook access" and "MCP access" included, and "on Free plans, all users are Admins". Jira's free plan cannot shape permissions (finding 16). Trello is "Free for up to 10 collaborators per Workspace" and "Up to 10 boards per Workspace". Rates: Linear "2,500 requests per hour" for a key; Jira "20 write operations per 2 seconds" and "100 write operations per 30 seconds" on one work item; Monday.com's daily limits by plan are a lead (200 calls a day on the free plan, on a page of the maker that an agent read). Sources: MO-pricing, LN-pricing, LN-roles, LN-rate, JI-free, JI-rate, TR-pricing. Read at the source, but for the lead named. No file of the framework speaks of it.

## What an owner sees in their own system, and what stays in files

This section is my reading of the framework's files against the findings; no page of a maker says it.

**Finding 25. What a system can show of the framework's work is the task, and not who works.** An item with its description, its points, a holder that is an account, links, comments, a state and a place in an order can all stand in each of the six (findings 3 to 20). What has no home there, by the findings: the session that holds a task and the name that a message reaches (finding 9; `templates/tasks-roster.md`:14); the branch or folder that the work is on, "Work is on" of the roster (`templates/tasks-roster.md`:15), for which GitHub alone was seen to have a link from an issue to a branch (`gh issue develop`, in the list of subcommands, not read further); the line "On hold" of the whole list (`templates/tasks-roster.md`:11, `roles/holding-a-task.md`:19); and a wait on what is no item (finding 12). Bears on `Design/tasks.md`:180: "neither `tasks/` nor the roster is made", while the roster holds three things that no system was found to hold.

**Finding 26. The Director's own files are not tasks and no system was read for them.** The sheet, the board, the reports and the records stand in `.director/` and `reports/` by the framework's files (`roles/director.md`:17, 60). An owner who looks into their system sees none of them there. `Design/directors-board.md`:69 and `Design/tasks.md`:164 to 166 make the breakdown "from the task files and the roster", and its links open a task's file; for a list elsewhere no file says what the breakdown is made from or what its links open.

## Where two homes for one thing would arise

My reading, from the findings and the files named.

| The thing | The homes | Finding, and the framework's line |
|---|---|---|
| The holder | The system's field (an account) and whatever names the session; where the roster is not made, no file names it | 9; `Design/tasks.md`:31, 152, 180 |
| Where it stands | The newest comment, the item's status, the column of a board, and in GitHub an artifact | 14; `Design/tasks.md`:33 |
| The points of the end | A checklist in the description, and child items | 4, 5; `Design/tasks.md`:30 |
| The end | The system's "closed", which a merge can set, and the framework's end with ticks, evidence and a reading | 18; `roles/holding-a-task.md`:38 to 41 |
| The record | The ended item, which is edited, and the commit history of the repository, which holds the evidence that a tick names | 15; `roles/holding-a-task.md`:38 |
| The order | In GitHub, the project and the list of issues; an issue outside the project has none | 20; `Design/tasks.md`:35 |
| The name | The number, which changes on a move, and the title; a session's name is built on "the name of its task's file" | 1, 2; `roles/holding-a-role.md`:22 |
| The task itself | The item, and the file that a holder's page still tells of: `roles/holding-a-task.md`:17 to 41 tells the take, the standing and the end as rows and files, with one sentence for a list elsewhere (line 11) | `Design/tasks.md`:186, "a project never keeps the same task in two" |

## The rival answers, held against the findings

1. **The design's column holds as written:** no. It holds for the description (finding 3) and, with the conditions named, for the points (4, 5) and the links (11). It does not hold as written for the number (1), the one holder (6, 8, 9), the newest comment (13, 14), the closed issue that nobody edits (15, 16) and the order of the board (20).
2. **Some of the eight are held by agreement or not at all:** yes, in every system (1, 6, 8, 12, 13, 14, 15).
3. **A session does not reach them on the owner's word alone:** yes in part. A means exists everywhere (21); a person's sign-in or token comes first (22), an administrator may stand between (23), and a plan decides some things (24).
4. **No one column describes the systems:** yes. The trackers and the board services part at the link that blocks (11) and at the holder (6, 7); the trackers part from each other at the holder (6, 7) and at the ended item (15, 16).

## The check by another reader

A fresh agent that held no role and was not told what the study argues was given five findings as fifteen parts, with the pages they rest on, and the limits of the task in words. It was asked to say for each part whether the page says it, to look for where a claim is wrong or too strong, and to add anything else on the pages that bears against a claim. It read all fifteen pages itself, in memory, with a script of its own, on 2026-12-25.

| Finding | The parts that were held against the page | Result |
|---|---|---|
| 6, GitHub | Up to 10 assignees; adding does not replace those assigned; only users with push access can add | Each holds in the page's own words |
| 16, Jira | `jira.issue.editable` = `false` disables editing on a status; closed items are not editable by default; closed items can be reopened | Each holds; the second and third hold for the workflow that carries the property and for the status that comes with Jira, and not for every workflow |
| 7, 10 and 1, Linear | One assignee at a time; an app becomes the delegate and not the assignee; a new ID on a move to another team | Each holds; the delegate needs the scope `app:assignable` |
| 11, 7 and 8, GitLab | Blocking links on paid tiers; several assignees on paid tiers; `lock_version` protects title and description only | Each holds; the first as a mark on a section and not a sentence; the third from version 19.7 and only when the caller sends it |
| 11, 1, 6 and 15, Trello | No built-in dependency; the card's number can change on a move; several members; an archived card can be sent back | Each holds; the page does not say which moves change the number |

No part was found wrong. The conditions that the checker named are written into findings 4, 6, 7, 10, 11 and 16 above, each marked where the sentence is the checker's reading and not mine. Two remarks of the checker are not in a finding: GitHub's two pages name the right to assign differently ("write access" on one, "push access" on the other), and Jira's page of properties lists a stronger one, `jira.permission.edit.denied`, which the checker read as holding "for all users including admins"; I did not read that sentence myself.

What the check does not cover: the other findings, the choice of the five (they are mine, and I chose those that the answer leans on most), and whether a system does what its page says.

## What is left open, and what was not checked

- **Nothing was tried.** Every finding is what a maker's page said on 2026-12-25. Whether a second assignee is refused, whether a closed Jira item refuses an edit, what a connector's tool does: not seen. An answer to any of these needs a system to be used, which the task stops at.
- **Monday.com's help and developer pages were not read** (see the method). Open there: whether an item's id survives a move, whether a people column can be held to one person, whether an item that is done can be locked, which plan has column permissions, and the administrator's step for the connector, on which two pages of the maker disagree.
- **Preview and new features** carry findings that may not last: GitHub's issue statuses and artifacts are in public preview; GitLab's `lock_version` came with version 19.7; Atlassian's command-line tool is to be replaced; Monday.com's schema says its activity log "will be capped to events from the last 90 days" from version 2027-01.
- **Not read:** GitHub's setting that switches off the closing of issues by a merge (the page was not found at the address tried); Jira's interface for ticking an action item; Linear's schema for programs, which stands on a code host outside the maker's pages; whether Trello's long `id` survives a move; the tools of Linear's connector by name; Jira Data Center; the systems left out under "What was not looked at".
- **Not asked:** how any harness other than the one I run in reaches these systems. The harnesses are the question of `tasks/harness-and-github-study.md`.
- **The survey** counts developers who answered one public survey in 2025, and its figures for GitHub and GitLab are for the host. It was used to choose and for nothing else.

## Leads, not followed

- GitHub's issue fields of type text and its artifacts are places for free text on an issue that are newer than the design's table.
- Linear's "delegate" and GitHub's assigning of an agent show that makers have begun to tell a holder that is a program from one that is a person.
- Atlassian has two connectors (one for Jira and its sister products, one for Trello) and two command-line tools, one of which is to go.
- GitLab's connector takes `description_edits` and a `lock_version`, which is the nearest thing found to a guarded tick.

## Sources

Every page was read on 2026-12-25. GH = `https://docs.github.com/en`, JS = `https://support.atlassian.com`, JD = `https://developer.atlassian.com`, GL = `https://docs.gitlab.com`, LN = `https://linear.app`, TS = `https://support.atlassian.com/trello/docs`.

| Short name | Address |
|---|---|
| GH-assign | GH`/issues/tracking-your-work-with-issues/using-issues/assigning-issues-and-pull-requests-to-other-github-users` |
| GH-rest-assignees | GH`/rest/issues/assignees` |
| GH-rest-issues | GH`/rest/issues/issues` |
| GH-rest-comments | GH`/rest/issues/comments` |
| GH-rest-best | GH`/rest/using-the-rest-api/best-practices-for-using-the-rest-api` |
| GH-close | GH`/issues/tracking-your-work-with-issues/administering-issues/closing-an-issue` |
| GH-status | GH`/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses` |
| GH-linkpr | GH`/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue` |
| GH-transfer | GH`/issues/tracking-your-work-with-issues/administering-issues/transferring-an-issue-to-another-repository` |
| GH-delete | GH`/issues/tracking-your-work-with-issues/administering-issues/deleting-an-issue` |
| GH-roles | GH`/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization` |
| GH-edits | GH`/communities/moderating-comments-and-conversations/tracking-changes-in-a-comment` |
| GH-tasklists | GH`/get-started/writing-on-github/working-with-advanced-formatting/about-tasklists` |
| GH-subissues | GH`/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues` |
| GH-deps | GH`/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies` |
| GH-fields | GH`/issues/tracking-your-work-with-issues/using-issues/managing-issue-fields-in-your-organization` |
| GH-artifacts | GH`/issues/tracking-your-work-with-issues/using-issues/using-artifacts-with-issues` |
| GH-search | GH`/issues/tracking-your-work-with-issues/using-issues/filtering-and-searching-issues-and-pull-requests` |
| GH-proj-table | GH`/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout` |
| GH-proj-api | GH`/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects` |
| GH-proj-auto | GH`/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations` |
| GH-graphql | GH`/graphql/reference/projects` |
| GH-pat-policy | GH`/organizations/managing-programmatic-access-to-your-organization/setting-a-personal-access-token-policy-for-your-organization` |
| GH-oauth-restrict | GH`/organizations/managing-oauth-access-to-your-organizations-data/about-oauth-app-access-restrictions` |
| GH-cli | `https://cli.github.com/manual/gh_issue` and its pages `gh_issue_edit`, `gh_issue_close`, `gh_issue_comment`, `gh_project` |
| GH-mcp | `https://github.com/github/github-mcp-server` (the README) |
| JI-rest | JD`/cloud/jira/platform/rest/v3/api-group-issues/` |
| JI-rest-comments | JD`/cloud/jira/platform/rest/v3/api-group-issue-comments/` |
| JI-rest-agile | JD`/cloud/jira/software/rest/api-group-issue/` |
| JI-rate | JD`/cloud/jira/platform/rate-limiting/` |
| JI-keys | JS`/migration/kb/migration-of-jiras-historical-keys-for-issues-and-projects/` |
| JI-wfprop | JS`/jira-cloud-administration/docs/use-workflow-properties/` |
| JI-wfprop-add | JS`/jira-cloud-administration/docs/add-a-workflow-property/` |
| JI-kb-closed | JS`/jira/kb/edit-jira-work-items-after-they-are-closed/` |
| JI-status | JS`/jira-cloud-administration/docs/what-are-issue-statuses-priorities-and-resolutions/` |
| JI-archive | JS`/jira-software-cloud/docs/archive-an-issue/` |
| JI-links | JS`/jira-software-cloud/docs/link-issues/` |
| JI-flag | JS`/jira-software-cloud/docs/flag-an-issue/` |
| JI-shortcuts | JS`/jira-software-cloud/docs/markdown-and-keyboard-shortcuts/` |
| JI-rank | JS`/jira-software-cloud/docs/enable-ranking/` |
| JI-free | JS`/jira-cloud-administration/docs/what-is-the-free-jira-cloud-plan/` |
| JI-rovo | JS`/rovo/docs/collaborate-with-your-rovo-agent-on-work-items/` |
| JI-token | JS`/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/` |
| JI-acli | JD`/cloud/acli/guides/introduction/` |
| JI-acli-cmds | JD`/cloud/acli/reference/commands/jira-workitem/` |
| JI-mcp-start | JS`/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/` |
| JI-mcp-tools | JD`/cloud/rovo-mcp/guides/supported-tools/` |
| JI-mcp-auth | JD`/cloud/rovo-mcp/guides/authentication-and-authorization/` |
| MO-schema | `https://api.monday.com/v2/get_schema?format=sdl` |
| MO-pricing | `https://monday.com/pricing` |
| MO-mcp-page | `https://monday.com/w/mcp` |
| MO-mcp | `https://github.com/mondaycom/mcp` (the README) |
| MO-mcli | `https://github.com/mondaycom/mcli` (the README) |
| GL-manage | GL`/user/project/issues/managing_issues/` |
| GL-multi | GL`/user/project/issues/multiple_assignees_for_issues/` |
| GL-api-issues | GL`/api/issues/` |
| GL-linked | GL`/user/work_items/linked_items/` |
| GL-discussions | GL`/user/discussions/` |
| GL-sort | GL`/user/project/issues/sorting_issue_lists/` |
| GL-markdown | GL`/user/markdown/` |
| GL-pat | GL`/user/profile/personal_access_tokens/` |
| GL-cli | GL`/cli/issue/` |
| GL-mcp | GL`/user/model_context_protocol/mcp_server/` |
| GL-mcp-tools | GL`/user/model_context_protocol/mcp_server_tools_work_items/` |
| LN-create | LN`/docs/creating-issues` |
| LN-assign | LN`/docs/assigning-issues` |
| LN-property | LN`/docs/issue-property` |
| LN-archive | LN`/docs/delete-archive-issues` |
| LN-display | LN`/docs/display-options` |
| LN-editor | LN`/docs/editor` |
| LN-comments | LN`/docs/comment-on-issues` |
| LN-sub | LN`/docs/parent-and-sub-issues` |
| LN-agents | LN`/developers/agents` |
| LN-api | LN`/docs/api-and-webhooks` |
| LN-mcp | LN`/docs/mcp` |
| LN-roles | LN`/docs/members-roles` |
| LN-pricing | LN`/pricing` |
| LN-rate | LN`/developers/rate-limiting` |
| LN-github | LN`/docs/github` (a lead; not opened by me) |
| TR-objects | JD`/cloud/trello/guides/rest-api/object-definitions/` |
| TR-rest-cards | JD`/cloud/trello/rest/api-group-cards/` |
| TR-api-intro | JD`/cloud/trello/guides/rest-api/api-introduction/` |
| TR-auth | JD`/cloud/trello/guides/rest-api/authorization/` |
| TR-deps | TS`/creating-and-managing-task-dependencies/` |
| TR-comments | TS`/commenting-on-cards/` |
| TR-archive | TS`/archiving-and-deleting-cards/` |
| TR-member | TS`/adding-a-member-to-a-card/` |
| TR-checklists | TS`/adding-checklists-to-cards/` |
| TR-mcp | TS`/connect-trello-to-ai-assistants-with-trello-mcp/` |
| TR-pricing | `https://trello.com/pricing` |
| The survey | `https://survey.stackoverflow.co/2025/technology/` |

The script and the notes that I kept while reading stood in the session's own scratch folder, outside the repository. They are temporary and no finding rests on them: each finding rests on the page named.

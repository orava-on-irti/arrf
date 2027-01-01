# What changed in ARRF

For the Director of a project that works with ARRF and takes up a newer version. The newest version stands first. What a project meets that is new to ARRF stands in `README.md`.

<!-- For whoever writes a version's section. It is written for a Director that knows only the version before it. Each step says which file it touches and why, and can be done again without harm. -->
<!-- A section has only the headings that it needs, of these: To do in `.arrf/`; To do outside `.arrf/`, on the owner's yes; To ask the owner on its own; To tell the owner; New for the Director. -->
<!-- A released section is not changed. What was wrong in it, or no longer holds, is said in the newest section, which names it. -->

## How an update is done

1. **Which sections count.** The project's sheet names the version that the project works by, and `VERSION` the one installed. Each section below that is newer than the sheet's version counts, also where that is several. The older ones are not read. Where the sheet names no version, all count.
2. The project's `.arrf/` is saved as it stands, by a commit in its own git or as a dated copy that the project's version control does not take in.
3. The Director reads all the sections that count before it changes anything. The "To do" is what the project's own files need. The rest comes with the framework's files and asks nothing of the project.
4. The owner hears in a few lines what differs for them and what will be changed, once for all the versions together, and says yes once for all of it. Nothing is changed before that yes, in `.arrf/` either. Each thing under "To ask the owner on its own" is a question of its own in the same message. A yes to it goes on the sheet under "Standing permissions". Without one the old rule holds, and the sheet says so.
5. The steps are done from the oldest version to the newest, since a later one may build on an earlier. A step that a later section takes back is left out, and so is one that is done already, or that changes a file which the project does not have. Where a step names a file of the framework, the file as it is installed now is meant.
6. The journal gets one entry that names what was changed, and `tools/check.py` runs. The sheet gets the new version last, so that an update that broke off is seen and begins again at the first step.
7. Each live session is told which of its files changed. One in the middle of a task finishes that task by the old version.

## 0.1.1

The first talk asks less, the Director plans ahead, and ARRF has a section of its own in the project's rules file.

### To do in `.arrf/`

- **The board, under "Holder":** the line "Role file" becomes "Read again after a compaction, before anything else", with the files that `templates/directors-board.md` names. A Director went on from the harness's summary in two projects and read none of its files.
- **The board, under the goal:** a line "Ahead" says what the next release or stage is for and what waits for a later one. The Director now proposes that plan to the owner. A project that plans none leaves the line out. Where the board is at its cap, what has landed elsewhere leaves it first.
- **The notes:** the review of the Director is due after a release or another long stretch of work, and no longer at every tenth report, which a project that talks in the chat never reached. The row changes only where it still reads `default`.
- **A file `.gitattributes`**, as `roles/director/setup.md` gives it, where `.arrf/` has its own git. It keeps line endings as they are. Git may then show every file there as changed once. That is expected, and gets a commit of its own.

### To do outside `.arrf/`, on the owner's yes

- **The line in the rules file** becomes a section of its own, `## ARRF`, as `roles/director/setup.md` gives it. It says what ARRF and its Director are and which task system the project uses, which the line did not, and that a role's files are read again after a conversation was summed up. What the project does not have, f.ex. a roster, is left out of it. The rest of the file stays as it is.
- **Each open task** gets a line `release` that names the release or stage it is due for, once the owner has said yes to the plan.

### To ask the owner on its own

- **The Director may do more than before.** The yes to the goal now also lets it build on a branch of its own, in a working copy of its own. Every change on the branch that the project's work stands on still waits for another yes.

### To tell the owner

- A Director whose work stops says so, with what would set it going again.
- An idea that is still open may be explored first. The Director then explores it with the owner, by talk, research and sketches, and builds nothing until the owner says so.

### New for the Director

`SKILL.md` and every file in `roles/` are written in plainer English, so almost every line of them differs from 0.1.0. A rule that this section does not name says what it said before.

In the work:

- The Director's file says what a Director is: a generalist and a coordinator, who says what seems wrong and leaves the fixing to the role that knows the field.
- Before a brief is written the Director opens the goal itself and searches the project's design, and the brief or the task links what was found. The Director also asks whether the thing asked for is what the goal needs.
- A Researcher explores an open question and says where each idea breaks, and never lines up solutions to choose from. A brief for research asks a question, and the Director's own opinions go in as claims to test.
- A Researcher hands back the questions that its study raised, and the Director decides which are studied next.
- Where people will look at the work, a review also lists what a visitor may stumble over, apart from its findings.
- Before a test, what each outcome will lead to is written down, and nothing lands in a working copy that a long run uses.
- Before the owner leaves, the Director starts the sessions that the absence will need.
- A project's own rule that building needs the owner's word holds while the owner is away too.
- `roles/director/harness.md` says what is known of how a session gets its role's files back after a compaction.

In the project's files:

- A yes of the owner's that holds only until something comes true stands on the board under "Owed", and the task that ends it is opened on the same day.
- A ruling of the owner's that stands in the notes counts as much as one on the sheet.
- A session that holds another role writes in the Director's folder only in the inbox and in its own row of the roster.
- A plain list that already names each line's holder is the roster too.
- A log that is written newest first carries the key `newest: first` beside `changes: append`.

In the tools and around them:

- `tools/wake.py` wakes a session in a harness that has no timer of its own.
- A branch that the sheet names in backticks as one that stays is no longer named by the check, nor is one that a named branch holds whole.
- From this version on each release has a tag, and the README says how to stay on one.
- The research behind the framework is published in `research/`, with five studies of our own tests.

Only where a project is new to ARRF, or changes over to it. An update passes these by:

- The first talk asks one question, what the project is for. Every other question waits for its occasion, and what went wrong before is no longer asked.
- In a project that belongs to others, their rules for work from outside are read first, also those on work made with AI.
- A new project whose owner reads it in a tool that hides dotted folders gets another folder name.
- `roles/director/running-project.md` says when not to change over, and what often collides.
- A project that changes over compares its old rules with the framework's before the owner is asked, and someone else checks that list.
- On a running project only the board, the sheet and the notes are made at once. The other files wait for their occasion.
- ARRF's section for the rules file has a ready form.

## 0.1.0

The first version that was published. A project that worked with ARRF before it keeps its files in `.director/` and follows `Design/moving-into-arrf.md`.

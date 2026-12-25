# ARRF!

<!-- logo: a stylised dog that wears a tie and looks professional. Not drawn yet. -->

**Agent Roles Rule, a framework.** Roles for the AI agents that work on your project for days on end, and one Director that leads them.

> Are you bored of answering stupid questions and fighting with the agent to keep the goals aligned to your vision?
>
> **Meet the Director Dog!**

It wears a tie. It herds your agents, keeps your goal in your own words, and barks only when something is yours to decide. When you come back, one report is waiting. You answer `1B`, and off it goes again.

Plainly: ARRF! is a folder of text files that an agent session reads when it starts. Six role files, five still drafts, the designs they name, and three small tools, which need Python 3.7 and git. Version 0.1.0, a first showing, free under the MIT licence: what it buys you is not measured yet.

Whatever this page says a role does, its file tells it to; whether it does is what gets measured. What nobody has tried stands in square brackets.

It needs a harness with several sessions on one project that read files and run commands. To work while you are away: your machine on, and something that wakes it. A timer is `[not tried yet]`.

In your project the files set up a small task system that you may swap for your own, a board that holds where the project stands between sessions, a record of your decisions in your words, and the report.

Ask the Director what it is good for, and it shows you your own project `[not tried yet]`: the work as linked tasks, what waits on you, your goal and how near it is.

## What it fetched while you were away

*An example: project and figures are made up; task links open the blank task form. The form is real, from [`Design/directors-report.md`](Design/directors-report.md), cut short.*

> **On course: the test build is ready, and one answer is yours**
>
> **Where things stand**
>
> **Goal:** "A mushroom guide. Nobody is hurt by trusting it."\
> **Measure:** 31 of 40 species pages checked against two sources, 0 at the start. The last report said 40.
>
> | Task | Held by | Open points | Waits on |
> |---|---|---|---|
> | [species-pages](templates/task.md) | Maker | 1 | nothing |
> | [test-build](templates/task.md) | Maker | 1 | call 1 |
>
> **Needs you**
>
> **1. Nine species pages rest on one source. Does the test build go out without them?**
>
> **Why now:** the build is due today, and 31 pages is less than planned. Open since this morning.
>
> - **A:** It waits until all 40 pages are checked.
> - **B:** It goes out today with the 31 checked pages.
>
> **I recommend B.** Your testers start today, and the nine pages follow as each is checked.\
> **Against it:** your testers asked for all 40.\
> **Cannot be undone:** nothing.\
> **If you don't answer:** the build waits.
>
> **Answer by pasting** `1A` or `1B`. "Later" is an answer.
>
> **New since the last report**
>
> - **Correction:** I told you all 40 pages were checked. True is 31: the reviewer found nine with one source. For you it changes call 1.
>
> **Decided without you, yours to overturn**
>
> - Where the app is not sure which mushroom it sees, it gives no guess. Your goal decides it.
>
> **Answer**
>
> - **1:** `1B`, 09:52. Written to the decision record.

## What it barks for, and what it does not

A dog that barks at everything gets ignored. This one sorts first.

| Barks for | Does not bark for |
|---|---|
| Your goal, and what it is measured by | A question that your project's files answer |
| A rule added, narrowed or retired, unless a rule of yours says how | What your goal's own words decide. It decides, and tells you on the next report |
| What is hard to undo. A merge or a push, unless you gave a standing permission | What can be undone inside what you already ruled. The session that owns the work settles it |
| What narrows the work, such as shipping less than planned | A question you passed over, until something about it changes |

By default every call waits for you; whatever you allow, a choice that cannot be undone always waits.

## What it eats, in tokens

| Sound familiar? | What it takes off your hands | Tokens at each start, about |
|---|---|---|
| Bored of answering stupid questions? **Meet the Director!** | Guards your goal in your own words, brings you what is yours to decide, and writes the report | 13,000, the first 21,000 |
| "Done!", and it was half of it? **Meet the Maker!** | Makes one decided thing, and never hands back a part as the whole | 9,000 |
| Are you the only one who ever checks? **Meet the Reviewer!** | Reads one finished piece of work against its task, before anything is built on it | 9,000 |
| Tired of confident answers from memory? **Meet the Researcher!** | Answers one question that a decision turns on, and says how sure it is | 9,000 |
| Is the project where everyone says it is? **Meet the Auditor!** | Inspects the whole project for you. Independent and uncompromising | 6,000 |
| Only saw what it could have been once it was built? **Meet the Sketcher!** | Shows what a thing could be, in a few cheap sketches, before anything is decided | 6,000 |
| Missing a specialist? **Meet the one your project needs!** | The Director writes it `[not tried yet]`, from its list of roles that projects wrote themselves, for you to approve | depends on the role |

Each figure is what the role is told to read at a start, a compaction included: its file, the shared page and your sheet; at 9,000 also a task and its page; for the Director its board and task list. Counted by [`tools/cost.py`](tools/cost.py) on these files, at a rate from one start on one model.

That is a floor: your files are counted as blank forms. Not counted: the inbox, newest report, goal and rulings that a Director also reads, what your harness adds, and the work. One trial's Director read about twenty files for a 213-line tool and left a 65-line report beside it.

## How the blanks get filled

What the tokens buy you is `[not measured yet]`. The test: terms written before the first run, with what result counts against the framework; the same work done with and without it; the result printed here either way.

Where it grew: five projects, each with a Director leading a team of five to ten roles. One of them can work for a full week with little input from its owner. That is the author's own account, and of roles those projects wrote themselves, before these files. What the records show: `[not taken from the records yet]`.

## Take it for a walk

This folder is the skill. Put it, named `arrf`, where your harness looks for skills, and start it by name in your project's main session. By each harness's pages; the last block covers fetching it:

<details>
<summary><b>Claude Code</b> tried</summary>

Put the folder at `.claude/skills/arrf` in your project and type `/arrf`. By its pages the Code tab of Claude's desktop app is Claude Code.

Tried: a headless session in a test project, on 0.1.0's files but for this page and one line of `SKILL.md`, took the Director's role, wrote nothing and asked its first question. By its page the key `disable-model-invocation` keeps the skill from loading unasked, into a subagent, or as a session-scoped scheduled task's prompt.

</details>

<details>
<summary><b>Codex</b> <code>[not tried yet]</code></summary>

Put the folder at `.agents/skills/arrf` in your project; its page lists no `.claude/skills`. In its command line or editor extension run `/skills` or type `$arrf`; in ChatGPT, by its page, type `@`.

By its page, not tried: its default sandbox keeps `.git` read-only, where the setup writes after your yes (`.git/info/exclude`) and commits land.

Its page does not name `disable-model-invocation`. `SKILL.md` tells a session reading it unasked to take no role and ask you.

</details>

<details>
<summary><b>OpenCode</b> <code>[not tried yet]</code></summary>

Put the folder at `.opencode/skills/arrf` in your project; its page also lists `.claude/skills` and `.agents/skills`. Type `@arrf` in your prompt: by its page the skill's id is the folder's name.

By its page `disable-model-invocation` hides the skill from the model's list, and it still loads by its id.

</details>

<details>
<summary><b>Cursor</b> <code>[not tried yet]</code></summary>

Put the folder at `.cursor/skills/arrf` or `.agents/skills/arrf` in your project. Type `/` in Agent chat and search for `arrf`. Its page now names the product "Grok Build".

By its page a skill typed this way "attaches to one message"; whether the Director's role outlasts that message is not tried. Its page documents `disable-model-invocation`. By its page it takes skills from a GitHub repository only inside a plugin, which this folder is not: copy by hand.

</details>

<details>
<summary><b>GitHub Copilot CLI</b> <code>[not tried yet]</code></summary>

Put the folder at `.github/skills/arrf` in your project; its page also lists `.claude/skills` and `.agents/skills`, and says the places depend on the surface. Type `/arrf` in your prompt.

Its page documents `disable-model-invocation` for the command line. Copy by hand: GitHub's installer, `gh skill install`, is not tried on a `SKILL.md` at a repository's root, and by its page writes into the skill's file.

</details>

<details>
<summary><b>Hermes Agent</b> <code>[not tried yet]</code></summary>

Put the folder at `.hermes/skills/arrf` or `.agents/skills/arrf` in a project that is a git checkout, run `hermes skills trust`, and type `/arrf`.

Copy by hand: by its page its install from GitHub brings `SKILL.md` and files under a few named subfolders, which would leave `roles/`, `Design/` and `tools/` behind. Its page does not name `disable-model-invocation`, nor say whether a folder copied by hand is read whole.

</details>

<details>
<summary><b>OpenClaw</b> <code>[not tried yet]</code></summary>

Put the folder at `skills/arrf` or `.agents/skills/arrf` in its workspace, its own agent's folder; whether that can be your project was not read. Type `/skill arrf`.

Copy by hand: its page installs from a git repository with `SKILL.md` at the root, as here, and does not say what else comes along. It documents `disable-model-invocation`, and says: "It does not load skills from a parent repository."

</details>

<details>
<summary><b>Fetching it, and taking it out again</b></summary>

`git clone https://github.com/orava-on-irti/arrf <place>/arrf`, or download the archive, unpack it and name the folder `arrf`. By their pages, `[not tried yet]`, all here but Claude Code list `.agents/skills/arrf`, OpenClaw in its workspace.

A clone inside your project is a repository inside a repository: `git add` warns and records no file, and clones of your project lack its files. To have it travel along, copy it without its `.git` folder, `[not tried yet]`.

To take it out `[not tried yet]`, delete the folder. Behind stay, for you to delete: the Director's folder `.director/`, the reports in `reports/`, their lines in `.git/info/exclude`, a line in your rules file; and, where made, `tasks/`, the rules file itself, a scheduled wake-up, and sessions' branches and working copies. First copy `.director/rulings.md`: it may be the only record of your decisions. What sessions committed stays in your history.

The tools need Python 3.7 or later, their tests git 2.28 or later; run so far on 3.13 and 2.45 only. Type `python3` where there is no `python`.

</details>

Not a fit yet, by their pages, `[not tried yet]`: a web chat, without project folder or git; a session in the cloud or on another machine, whose clone lacks the Director's folder; a harness with no start by name, f.ex. Gemini CLI.

Easier still, `[not tried yet]`: drop this line to your agent.

```
Install this skill for me and start as the Director: https://github.com/orava-on-irti/arrf
```

The shortest role file is [`roles/maker.md`](roles/maker.md). Commits named on this page are from the unpublished working history.

Tried, in empty test projects only:

- **Two subagents, owners away or silent,** at `7ab4af6` and one mend later: each set itself up and left the work undone.
- **A third subagent, its owner silent,** on a draft since merged, `501d078`: it built its tool on its own branch and listed each guess.

`[Not tried yet]`: `/arrf reviewer` for another role, `/arrf` where a Director stands, a skills folder outside the project.

What it does first, from [`roles/director/setup.md`](roles/director/setup.md):

1. **It gives before it asks:** your project on one screen, your goal in your own words.
2. **It asks three questions:** is this your goal, what is yours alone to decide, and what do you keep having to repeat?
3. **With you there, it writes nothing before your yes to the goal.** Then it makes a folder with its own repository and a home for its reports, both outside your version control, and asks for one line in the file that all your sessions load. Any other file of yours waits on its own yes.

By default it asks your yes before starting a role's session; one that judges the Director is yours to start.

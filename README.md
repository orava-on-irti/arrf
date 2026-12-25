<p align="center">
  <img src="assets/arrf-logo.svg" width="72" height="72" alt="The ARRF! logo: the head of a tan dog with brown ears hanging down, above a red tie.">
</p>

<h1 align="center">ARRF!</h1>

<p align="center">
  <b>Agent Roles Rule, a framework.</b> Roles for the AI agents that work on your project for days on end, and one Director that leads them.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-1f6f78" alt="Licence: MIT"></a>
  <a href="VERSION"><img src="https://img.shields.io/badge/version-0.1.0-1f6f78" alt="Version: 0.1.0"></a>
  <img src="https://img.shields.io/badge/python-3.7%2B-1f6f78" alt="Python: 3.7 or later">
</p>

<p align="center">
  <img src="assets/director-dog-hero.svg" width="100%" alt="The Director Dog rides a bicycle. A tan dog in a white shirt collar and a red tie pedals a teal bicycle to the right, with no paw on the handlebars: one paw holds a notepad and the other writes on it with a pen. The tie and one ear fly back in the wind. Small type in the corner reads: draw a dog in a tie riding a bicycle, holding a notepad and a pen.">
</p>

> Are you bored of answering stupid questions and fighting with the agent to keep the goals aligned to your vision?
>
> **Meet the Director Dog!**

It wears a tie. It herds your agents, keeps your goal in your own words, and barks only when something is yours to decide. When you come back, one report is waiting. You answer `1B`, and off it goes again.

Plainly: ARRF! is a folder of text files that an agent session reads when it starts, and what this page says a role does is what its file tells it to do. Six role files, the designs they name, and three small tools, which need Python 3.7 and git. Version 0.1.0, a first showing, free under the MIT licence.

It grew out of five projects, each with a Director leading a team of five to ten roles that the project wrote for itself. One of those projects, on roles of its own, can work for a full week with little input from its owner.

It needs a harness with several sessions on one project that read files and run commands. To work while you are away: your machine on, and something that wakes it.

In your project the files set up a small task system that you may swap for your own, a board that holds where the project stands between sessions, a record of your decisions in your words, and the report.

At the start, ask the Director what it is good for, and it shows you your own project, as far as it can by then: the work as linked tasks, what waits on you, your goal and how near it is.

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
| Missing a specialist? **Meet the one your project needs!** | The Director writes it, from its list of roles that projects wrote for themselves, for you to approve | depends on the role |

Each figure covers the framework's own files that a role reads when it starts, and again after a compaction. Your own files, what your harness adds and the work itself come on top.

## Take it for a walk

This folder is the skill. Put it, named `arrf`, where your harness looks for skills, and start it by name in your project's main session. A role's name after the skill's name starts that role, f.ex. `/arrf reviewer`; the skill's name alone starts the Director. Open your harness's block; the last one says how to fetch the folder and how to take it out again. A session that loads the skill unasked takes no role and asks you.

<details>
<summary><b>Claude Code</b></summary>

Put the folder at `.claude/skills/arrf` in your project and type `/arrf`. In a local session of the Code tab of Claude's desktop app, do the same.

</details>

<details>
<summary><b>Codex</b></summary>

Put the folder at `.agents/skills/arrf` in your project, not at `.claude/skills`. In its command line or editor extension run `/skills` or type `$arrf`; in ChatGPT's desktop app, type `@` and select it.

Codex's default sandbox keeps `.git` read-only, and the setup writes there after your yes (`.git/info/exclude`), as do commits. If Codex refuses those writes, that is why; allowing them is yours.

</details>

<details>
<summary><b>OpenCode</b></summary>

Put the folder at `.opencode/skills/arrf`, `.claude/skills/arrf` or `.agents/skills/arrf` in your project. Type `@arrf` in your prompt: the word after `@` is the folder's name, so the folder has to be named `arrf`.

</details>

<details>
<summary><b>Cursor</b></summary>

Put the folder at `.cursor/skills/arrf` or `.agents/skills/arrf` in your project. Type `/` in Agent chat and search for `arrf`.

Cursor attaches a skill typed this way to one message. If the Director's role does not last beyond it, use the skill as a Custom Mode, Cursor's way to keep a skill on for a whole session. Copy the folder by hand: Cursor imports skills from a GitHub repository only inside a plugin, which this folder is not.

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

Put the folder at `.github/skills/arrf`, `.claude/skills/arrf` or `.agents/skills/arrf` in your project. Type `/arrf` in your prompt.

Copy the folder by hand: GitHub's installer, `gh skill install`, writes into the skill's file.

</details>

<details>
<summary><b>Hermes Agent</b></summary>

Put the folder at `.hermes/skills/arrf` or `.agents/skills/arrf` in a project that is a git checkout, run `hermes skills trust`, and type `/arrf`.

Copy the folder by hand: Hermes Agent's install from GitHub brings `SKILL.md` and a few named subfolders, and would leave `roles/`, `Design/` and `tools/` behind.

</details>

<details>
<summary><b>OpenClaw</b></summary>

Put the folder at `skills/arrf` or `.agents/skills/arrf` in OpenClaw's workspace, the folder its agent works in: it loads skills from there and not from a parent repository. Type `/skill arrf`.

Copy the whole folder by hand, so that every subfolder comes along.

</details>

<details>
<summary><b>Fetching it, and taking it out again</b></summary>

`git clone https://github.com/orava-on-irti/arrf <place>/arrf`, or download the archive, unpack it and name the folder `arrf`. `.agents/skills/arrf` is a place in every block here but Claude Code's, for OpenClaw in its workspace.

A clone inside your project is a repository inside a repository: `git add` warns and records no file, and clones of your project lack its files. To keep the folder in your project's own version control, copy it without its `.git` folder.

To take it out, delete the folder. What the Director made stays behind, for you to delete: its folder `.director/`, the reports in `reports/`, their lines in `.git/info/exclude`, a line in your rules file; and, where made, `tasks/`, the rules file itself, a scheduled wake-up, and sessions' branches and working copies. First copy `.director/rulings.md`: it may be the only record of your decisions. What sessions committed stays in your history.

The tools need Python 3.7 or later, their tests git 2.28 or later. Type `python3` where there is no `python`.

</details>

Or hand this line to your agent:

```
Install this skill for me and start as the Director: https://github.com/orava-on-irti/arrf
```

The framework does not fit a chat on the web, which has no project folder and no git; a session in the cloud or on another machine, whose clone lacks the Director's folder; or a harness that cannot start a skill by name.

What it does first, from [`roles/director/setup.md`](roles/director/setup.md):

1. **It gives before it asks:** your project on one screen, your goal in your own words.
2. **It asks three questions:** is this your goal, what is yours alone to decide, and what do you keep having to repeat?
3. **With you there, it writes nothing before your yes to the goal.** Then it makes a folder with its own repository and a home for its reports, both outside your version control, and asks for one line in the file that all your sessions load. Any other file of yours waits on its own yes.

By default it asks your yes before starting a role's session; one that judges the Director is yours to start.

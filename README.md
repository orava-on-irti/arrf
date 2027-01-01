<p align="center">
  <img src="assets/arrf-logo.svg" width="72" height="72" alt="The ARRF! logo: the head of a tan dog with brown ears hanging down and heavy eyelids, above a red tie.">
</p>

<h1 align="center">ARRF!</h1>

<p align="center">
  <b>Agent Roles Rule, a framework.</b> Roles for the AI agents that work on your project for days on end, and one Director that leads them.
</p>

<p align="center">
  <a href="https://arrf.onirti.fi"><img src="https://img.shields.io/badge/home-arrf.onirti.fi-d5392d" alt="Home page: arrf.onirti.fi"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-1f6f78" alt="Licence: MIT"></a>
  <a href="VERSION"><img src="https://img.shields.io/badge/version-0.1.1-1f6f78" alt="Version: 0.1.1"></a>
  <img src="https://img.shields.io/badge/python-optional-1f6f78" alt="Python: optional">
</p>

<p align="center">
  <img src="assets/director-dog-hero.svg" width="100%" alt="The Director Dog rides a bicycle. A tan dog in a white shirt collar and a red tie pedals a teal bicycle to the right, with no paw on the handlebars: one paw holds a notepad and the other writes on it with a pen. The tie and one ear fly back in the wind. Small type in the corner reads: draw a dog in a tie riding a bicycle, holding a notepad and a pen.">
</p>

> Are you bored of answering stupid questions and fighting with the agent to keep the goals aligned to your vision?
>
> **Meet the Director Dog!**

It wears a tie. It herds your agents, keeps your goal in your own words, and barks only when something is yours to decide. When you come back, one report is waiting. You answer `1B`, and off it goes again.

**Throw it a project.** Start your coding agent in your project's folder and hand it this line:

```
Install this skill and start working as the Director: https://github.com/orava-on-irti/arrf
```

It reads your project and asks you one thing: what is this for? Good to know first: it [eats tokens](#what-it-eats-in-tokens) while you are away, and you use it [at your own risk](#take-it-for-a-walk). Rather install it yourself? [Here are the steps](#take-it-for-a-walk) for each agent.

Plainly: ARRF! is a folder of text files that an agent session reads as it works: a file for each role, and a few optional small tools. Version 0.1.1, free under the MIT licence.

It grew out of five projects, each with a Director leading a team of five to ten roles that the project wrote for itself. One of them can work for a full week with little input from its owner, on its own roles and not the ones here.

Its parts were tested, and the [studies](research/index.md) tell what failed as well. Whether it beats working without it, or with another framework, is not measured yet. That comes next on the [roadmap](ROADMAP.md).

What you get:

- **Your goal, in your words.** Every piece of work is held against it.
- **Work that goes on without you.** Each guess is marked, yours to overturn.
- **One report when you return.** Like the one below, with questions only when really needed.
- **All work in one table.** Who holds it, how far it is, what it waits on.
- **A role for each kind of work.** Each keeps what it learned in your project, and the Director proposes more when the project needs them.
- **A memory in files.** It outlasts every session.

The [full list](#every-trick-it-knows) is at the end of the page.

## What it fetched while you were away

*The project is made up, the layout is the real one.*

> **Slipping: the test build is ready with 31 of 40 pages, and one answer is yours**
>
> **Where things stand**
>
> **Goal:** "A mushroom guide. Nobody is hurt by trusting it."\
> **Measure:** 31 of 40 species pages checked against two sources, 0 at the start. The last report said 40: see the correction.
>
> | Task | Held by | Open points | Waits on |
> |---|---|---|---|
> | species-pages | Maker | 1 | nothing |
> | test-build | Maker | 1 | call 1 |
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
> **Cannot be undone:** the build, once your testers have it.\
> **If you don't answer:** the build waits.
>
> **Answer by pasting** `1A` or `1B`. "Later" is an answer.
>
> **New since the last report**
>
> - **Correction:** I told you all 40 pages were checked. The true number is 31: the reviewer found nine with one source. For you it changes call 1.
>
> **Decided without you, yours to overturn**
>
> - Where the app is not sure which mushroom it sees, it gives no guess. Your goal decides it.

After your answer, the Director adds:

> **Answer**
>
> - **1:** `1B`, 09:52. Written to the decision record.

## What it barks for, and what it does not

A dog that barks at everything gets ignored. This one sorts first.

| Barks for | Does not bark for |
|---|---|
| Your goal, and what it is measured by | A question that your project's files already answer |
| A rule added, narrowed or retired | What your goal's own words decide. It decides, and tells you on the next report |
| What is hard to undo. A merge or a push, unless you gave a standing permission | What can be undone inside what you already ruled. The session that owns the work settles it |
| What narrows the work, such as shipping less than planned | A question you passed over, until something about it changes |

By default every call waits for you; whatever you allow, a choice that cannot be undone always waits.

## What it does first

1. **It reads your project and shows you what it found, before it asks anything.** On one screen: what the project is, your goal as your files hold it, and what work is open.
2. **Then it asks one thing: what is this for?** It gives its own reading first, so a plain yes may do. After your answer it tells you what it starts with and what you will hear next, and goes to work. Anything else it asks only when the work first needs it.
3. **With you there, it writes nothing before your yes to the goal; if you leave, it starts anyway and leaves your own branch as it was.** Say so when you leave: not every agent has a timer that lets it notice. After your yes it makes its one folder and builds on a branch of its own, and nothing reaches your own branch without another yes. Without git it asks before it changes a file of yours. Left alone, it makes that folder and works on the goal as it read it, on a branch or, without git, in a folder of its own. Nothing leaves your project.

Then ask it what it is good for: it shows you on your own project.

**Only a small wish, and no Director yet?** Type it after the name, as in `/arrf find the broken links in my notes`. You get that one thing, beside your own files until you say yes, and nothing is set up: no board, no team, no questions about goals.

ARRF itself sends nothing anywhere, and your agent's permission prompts work as before. The Director asks before it starts another role's session, unless you allowed that once for all. By starting ARRF you ask for its short checks by a fresh agent. The Auditor judges the Director's work too, so only you start it.

## What changes in your project

```
your-project/
  .arrf/                  private, kept out of your git
    roles/
      director/           its board, your decisions, who does what
      <role>/             what each role learned and made here, and any role made for this project
    reports/              its reports to you
  tasks/                  shared in git, only on your yes
  CLAUDE.md or AGENTS.md  one short section, on your yes: what a Director is
```

`.arrf/` is in this copy alone: your git does not back it up, and no file of yours changes to keep it out.

**Nothing to install but ARRF itself.** Python and git are [optional](Design/without-python-or-git.md). Without Python the Director counts on its paws. Without git, may the Lord have mercy on your soul.

**[Easy to take out](Design/taking-arrf-out.md):**

1. Tell the Director: it stops its sessions and what wakes it, and on your yes takes the ARRF section out of your rules file.
2. Move `.arrf/` out of your project, whole. It keeps all its records together, and you delete it when you like.
3. Delete the folder `arrf` that the setup made, unless another project uses it, and commit if your git held it.

`tasks/` and what sessions committed stay yours, their branches too.

## What it eats, in tokens

> [!WARNING]
> **The Director keeps the work going, also while you are away, and that can eat your token budget quickly.** Every session it starts spends tokens of its own. Before you leave, tell it your limits, such as how many sessions may run at once and when to stop. It keeps an eye on the budget where your agent's tools show it. Say "hold" and it hands out no more work.

| Sound familiar? | What it takes off your hands | Tokens at each start, about |
|---|---|---|
| Bored of answering stupid questions? **Meet the Director!** | Guards your goal in your own words, brings you what is yours to decide, and writes the report | 17,000, the first run 27,000 |
| "Done!", and it was half of it? **Meet the Maker!** | Makes one decided thing, and never hands back a part as the whole | 10,000 |
| Are you the only one who ever checks? **Meet the Reviewer!** | Reads one finished piece of work against its task, before anything is built on it | 11,000 |
| Tired of confident answers from memory? **Meet the Researcher!** | Answers one question that a decision turns on, and says how sure it is | 12,000 |
| Is the project where everyone says it is? **Meet the Auditor!** | Inspects the whole project for you. Independent and uncompromising | 7,000 |
| Only saw what it could have been once it was built? **Meet the Sketcher!** | Shows what a thing could be, in a few cheap sketches, before anything is decided | 7,000 |
| Missing a specialist? **Meet the one your project needs!** | The Director writes it, from its list of roles that projects wrote for themselves, for you to approve | depends on the role |

Each figure covers the framework's files that a role reads at its start, and again after a long session was summed up. The Maker's, the Reviewer's and the Researcher's hold a task as well; the others work without one. A first piece of work, from the setup to a finished task, takes the Director through about 50,000 tokens of them in all. Your files, what your agent adds and the work come on top. A small wish takes about 3,000.

## Take it for a walk

You need:

- **A coding agent.** Claude Code, Codex, OpenCode, Cursor, GitHub Copilot CLI, Hermes Agent and OpenClaw each have their steps below. Yours is not among them? Any agent should do that can change files, run commands and have several sessions on one project.
- **A project in a folder on your computer**, since the Director keeps its files there. Working in the cloud or on a web page is untested and may not work.
- **Git, or this way without it:** on https://github.com/orava-on-irti/arrf press "Code", then "Download ZIP". Unpack it, name the folder `arrf` and put it where your agent's block puts it.

> **You use it at your own risk.** ARRF! comes with no warranty, and its makers are not liable for damage: the [licence](LICENSE) says so in full. Its rules are instructions to an AI agent, and an agent can get them wrong. Keep your agent's permission prompts on, and keep a copy elsewhere of whatever you cannot afford to lose. And for god's sake, install git.

The line at the top of this page has your agent do all of it. To do it yourself, open your agent's block and run its command once, in PowerShell or a terminal (in the old Command Prompt, `%USERPROFILE%` for `$HOME`). Then type what the block says. The next day, type the same: the Director reads its board and goes on.

Each command but Hermes Agent's runs in any folder, puts ARRF in your own skills folder for all your projects, and adds nothing to one. For one project alone, open "In one project".

<details>
<summary><b>Claude Code</b></summary>

1. Run:
   ```
   git clone https://github.com/orava-on-irti/arrf "$HOME/.claude/skills/arrf"
   ```
2. Start Claude Code in your project's folder, or a local session in the Code tab of Claude's desktop app, and type `/arrf`.

</details>

<details>
<summary><b>Codex</b></summary>

1. Run:
   ```
   git clone https://github.com/orava-on-irti/arrf "$HOME/.agents/skills/arrf"
   ```
2. Start Codex in your project's folder and type `$arrf`. In ChatGPT's desktop app, type `@` and pick `arrf`.

Codex's default sandbox keeps `.git` read-only, so a commit may be refused. Its page on approvals and the sandbox says how to allow one.

</details>

<details>
<summary><b>OpenCode</b></summary>

1. Run:
   ```
   git clone https://github.com/orava-on-irti/arrf "$HOME/.agents/skills/arrf"
   ```
2. Start OpenCode in your project's folder and type `@arrf`.

</details>

<details>
<summary><b>Cursor</b></summary>

1. Run:
   ```
   git clone https://github.com/orava-on-irti/arrf "$HOME/.agents/skills/arrf"
   ```
2. Open your project's folder in Cursor, type `/` in Agent chat and pick `arrf`.

Picked this way, the skill holds for one message. For a whole session, use it as a Custom Mode.

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

1. Run:
   ```
   git clone https://github.com/orava-on-irti/arrf "$HOME/.agents/skills/arrf"
   ```
2. Start Copilot in your project's folder and type `/arrf`.

</details>

<details>
<summary><b>Hermes Agent</b></summary>

1. In your project's folder, since Hermes Agent may change the skills in your own folder, run:
   ```
   git clone https://github.com/orava-on-irti/arrf .hermes/skills/arrf
   ```
2. Run `hermes skills trust`. Without it, or outside a git checkout, Hermes Agent loads no skill from a project.
3. Start Hermes Agent there and type `/arrf`.

</details>

<details>
<summary><b>OpenClaw</b></summary>

1. Run:
   ```
   git clone https://github.com/orava-on-irti/arrf "$HOME/.agents/skills/arrf"
   ```
2. In OpenClaw, type `/skill arrf`.

If it finds no such skill, fetch ARRF to `skills/arrf` in its agent's workspace.

</details>

<details>
<summary><b>In one project, kept in its git</b></summary>

1. In the project's folder, run for Claude Code:
   ```
   git clone https://github.com/orava-on-irti/arrf .claude/skills/arrf
   ```
   For any other agent but Hermes Agent:
   ```
   git clone https://github.com/orava-on-irti/arrf .agents/skills/arrf
   ```
   Run both where Claude Code and Codex share it.
2. Delete the `.git` inside that `arrf`, and no other: `Remove-Item -Recurse -Force .claude/skills/arrf/.git` in PowerShell, `rm -rf .claude/skills/arrf/.git` in a Unix shell. Then commit `arrf` with your project. Left there, your project records none of its files.
3. Start your agent there and type what its block says.

One person runs the Director there, since its folder stands in that person's copy alone. The others type a role's name after `/arrf`: the session asks whether to go on without a Director, and `/arrf` alone would set up a second one in their copy. They see `tasks/`, not the board, the decisions or the reports.

</details>

The name alone starts the Director. A role's name after it starts that role, as in `/arrf reviewer` or `$arrf reviewer`, and a wish after it starts on that wish. To update, run `git pull` in the folder that the command made. To stay on one version, run `git checkout v0.1.1` there, and `git checkout main` before you update again. A folder without its own `.git`, from a ZIP or in a project's git, you move out of your agent's skills folder, fetch again as the first time and, in a project's git, commit. Then tell the Director, and where the old folder lies: it shows you what differs and what your project needs changed, which it does on your yes.

## Every trick it knows

<details>
<summary><b>The full list, each with the file that says how it works</b></summary>

**For you**

- [**Easy start**](roles/director/setup.md): it reads your project before it asks anything
- [**Small wish**](roles/director/small-wish.md): one thing made beside your own files, and nothing set up
- [**Report**](Design/directors-report.md): where things stand, and questions only when really needed
- [**Views on request**](Design/directors-board.md#views-that-stand-alone): the tasks, the open questions, the goal
- [**Decision record**](roles/director.md#the-owner-and-the-goal): your words, dated, and two that collide come back to you
- [**Standing permissions**](templates/directors-sheet.md): say once what it need not ask again
- [**Hold**](roles/director.md#the-directors-limits): one word, and no more work is handed out

**For the work**

- [**Tasks**](Design/tasks.md): your reason, points to check, and the evidence beside them
- [**Your own task list**](Design/tasks.md#a-project-that-lists-its-work-elsewhere): a `TODO.md`, or a tracker (written, not tried yet)
- [**Course check**](roles/director/course-check.md): does it move the goal, and is it worth its cost?
- [**Wake-ups**](roles/director/wake-ups.md): a run that hangs is noticed while you are away
- [**Session memory check**](roles/director/harness.md): how much your agent keeps of a long session

**For the team**

- **Roles that ship**: [Director](roles/director.md), [Maker](roles/maker.md), [Reviewer](roles/reviewer.md), [Researcher](roles/researcher.md), [Auditor](roles/auditor.md), [Sketcher](roles/sketcher.md)
- [**Roles made for your project**](Design/role-files.md): proposed by the Director, approved by you, with a [list of ideas](roles/director/additional-roles.md)
- [**Kept lessons**](roles/holding-a-role.md#keeping-a-role-and-what-was-learned-in-it): what works in your project, and what failed and why
- [**Fixed limits**](roles/holding-a-role.md#the-fixed-limits): no approving for you, no writing in another's files, no changed records, no opened secrets
- [**Evidence**](roles/holding-a-role.md#the-standard-of-evidence): "done" is a claim until someone else has read what shows it
- [**Review of the Director**](roles/director/review.md): started by you, reported to you

**For your files**

- [**Records**](Design/records-and-live-state.md): each file says whether it may change
- [**Small rule set**](roles/director/rule-set.md): rules that collide or have outlived their reason come to you
- [**Tidying**](roles/director/upkeep.md): what is deleted without asking, and what waits for your yes
- **Small optional tools**, in Python: [check](tools/check.py) the board, make [reports](tools/report.py), count the [tokens](tools/cost.py), [wake](tools/wake.py) a Director whose program has no timer

</details>

## Where it runs next

The [roadmap](ROADMAP.md) says what each coming release is for. Found a problem? [Open an issue](https://github.com/orava-on-irti/arrf/issues).

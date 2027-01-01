---
title: What a person meets who uses the framework in a GitHub project with a harness of their own
status: finished 2026-12-25; no harness was run and nothing was installed; five findings were held against their sources by another reader
changes: frozen
---

> Narrowed 2026-12-25 after a second reader's check: `harnesses-and-github-narrowings.md` holds what was added, finding by finding.

# What a person meets who uses the framework in a GitHub project with a harness of their own

The task is `tasks/harness-and-github-study.md`. The study is written by a session that holds the Researcher's role. It says what is the case and proposes nothing.

## The hand-back

**What only the owner decides.**

1. Whether the skill is started in a harness other than Claude Code. This study ran none and installed nothing. Every sentence below about a harness says what its maker's pages say, and none says what the harness does. The Director passed on that the owner can try Codex, OpenCode, Claude's desktop app and the web forms of ChatGPT and Claude.
2. Whether an installer is downloaded to try it on the repository. `gh skill` and `npx skills` were read about and not run.
3. For which harnesses the published page speaks. `README.md:17` names any harness with several sessions; `README.md:108` to `114` say that one was tried.

**The answer.** A person on Claude Code, in a local session on one machine, meets the page as it is written. A person on another harness, or with the project on GitHub, meets these, in the order of how much stands on them:

1. **The start.** `README.md:104` gives one place and one word. Codex's pages list `.agents/skills` and no `.claude/skills`, and start a skill with `/skills` or `$`. OpenCode starts one with `@`. Gemini CLI's pages give a person no way to start a skill by its name (F1, F2, F5).
2. **The key.** `disable-model-invocation` (`SKILL.md:4`) is no field of the open specification. Four of the six harnesses document it; Codex's and Gemini CLI's pages do not (F4).
3. **A fresh clone has no Director.** `.director/`, `reports/` and the local exclude are in no clone: not in a cloud session of Claude Code, Codex or Copilot, not on a second machine. A skill in the person's home folder is not there either. No published file speaks of a cloud session (F16, F19).
4. **Codex's defaults.** Its pages say that `.git` is read-only in the default sandbox and that its app's working copies are on no branch. The local exclude, a commit and "a branch of its own" rest on both (F21, F22).
5. **GitHub's own ways.** No published file speaks of a remote, a pull request, a fork or a branch rule. The cloud forms of three harnesses hand work back by pushing a branch or opening a pull request, and the sheet's default says that a push needs the owner's yes (F28 to F31).
6. **Fetching, updating, removing.** No published file says how the folder is fetched, how a newer version is found or how the framework is taken out of a project. A clone into a folder inside the person's repository is an embedded repository, measured here (F10 to F15, F36).
7. **`python`.** The skill and the tools name the command `python`; PEP 394 says that some Linux distributions provide none (F17).
8. **Harness by harness.** F37 has, for fourteen named products, the place, the way a skill gets there, the start and the key. Two things in it stand out. Claude's web form takes a skill as an upload, and Claude Code's page says that an upload with a key outside the specification fails; `SKILL.md:4` is such a key (F38). Hermes Agent's install from GitHub copies `SKILL.md` and the files under five named folders, and the framework's `roles/`, `Design/`, `templates/` and `tools/` are none of them (F39).

**How sure.** That a page says a thing: sure, on the day it was read. That a person meets it: unsure wherever a harness would have to be run, which is marked at each finding. Two of the six documentation sites answered from another address than a year ago and one harness is announced as replaced, so these pages move.

**The rival answers.** The first holds for Codex, OpenCode and Gemini CLI at the start, and most for Gemini CLI; it does not hold for Cursor and Copilot, whose pages read `.claude/skills` and a typed `/name`. The second holds for the file and not for the place, the start word or the key. The third holds: it is the largest group of things that no file speaks of. The fourth does not hold alone, since findings F19 to F22 are about what the files take for granted and not about what the page explains.

## The frame, written 2026-12-25 19:53

Written before the findings. By then the holder had read the 37 published files, the Agent Skills specification and two pages of one harness's documentation; nothing else.

**The question.** What does a person who uses the framework in their own GitHub project, with their own harness, meet, from the first look at the repository to a Director that works in their project, that the 37 published files do not provide for or state wrongly?

**The decision that turns on it.** Which changes the Director proposes to the repository, the skill and its usage documentation after 0.1.0, before the owner makes the repository public.

**The case that raised it.** 0.1.0 was started on one harness, in empty test projects on one machine.

**The rival answers to what is the case.**

1. The asker's: the files leave gaps that stop a first try, since on another harness the folder cannot be found, started or followed.
2. The open format carries: the skill follows a format that several harnesses read, so a person on another harness meets little beyond another folder name.
3. The gaps lie with GitHub and not with the harness: a private folder outside version control, a merge on the owner's yes and a task list in files meet clones, cloud sessions, pull requests and branch rules.
4. The gaps lie in the usage documentation alone: the files work, and the README leaves the reader to guess how.

**The rule by which sources are chosen.** What a harness or GitHub publishes about itself, opened on its own site. A blog, a forum and a third party's summary are leads and are not cited. A claim about a harness that its own pages do not make is written "not found by these searches".

**The rule by which harnesses are chosen.** The two that the task names, Codex and Claude Code. Beside them each harness that publishes its own page on reading a folder with a `SKILL.md`, as far as the day allows: GitHub Copilot, since the question is about GitHub projects; Gemini CLI, Cursor and OpenCode. A harness is covered where its own documentation was opened, and no harness is run.

**The check.** The framework's own files, held against those sources line by line. A statement of the framework is "wrong" only where a source says otherwise in its own words, and "not provided for" where no published file speaks of a thing that a source shows the person will meet.

## How it was done

1. **The framework's side.** The 37 published files were read whole at commit `63f8f6b`: everything in the working copy but `tasks/` and `research/`. Line numbers are of that commit.
2. **The sources' side.** Every source in the table below was opened by the holder on 2026-12-25 at its own address, by a command that fetches the page and prints the lines that match a pattern. A quote in a finding is from those printed lines. The holder did not read every page whole, so a sentence elsewhere on a page that narrows a quote may have been missed.
3. **Leads.** Five search agents were started with the limits in words. Four reported before the findings were written: on Claude Code, on Gemini CLI, Cursor and OpenCode, on Copilot and the specification, and on GitHub, git, the `skills` installer and Python. The fifth, on Codex, reported after the findings were written; the Codex findings rest on the holder's own reading, and what that report adds stands under "Leads". An agent's report is a lead. Nothing is cited from one unless the holder opened the page, and where a finding uses a lead it says so.
4. **A second pass over the quotes.** After the findings were written, each quoted sentence was held once more against its page by a command that prints whether the words are on it. All were found. Some matched only after line breaks and the marks of a link inside the sentence were allowed for.
5. **Measured on this machine,** Windows, git 2.45.1, 2026-12-25: where a linked working copy's exclude file is, what `git add` makes of a repository inside a repository, and which of `python`, `python3` and `py` answer. No harness was run for it.
6. **A slip.** Early in the work the holder saved one public documentation page, Claude Code's page on skills, to a temporary file to read it by line. That is nearer to a download than the task's limit allows. The file was deleted at once, and every later page was printed and not saved.
7. **Deleted.** The scratch folder `embed-test`, which held the test of finding F11, was deleted when the study was written. It stood outside the repository.
8. **The list of harnesses grew after the findings were written.** At about 20:05 the Director sent three notes: the owner's names "codex, claude, hermes, openclaw, opencode", passed on and not read by the holder from the owner; the web forms of ChatGPT and Claude and Claude's desktop app, passed on the same way; and names of the Director's own judgement, Cursor, GitHub Copilot, Gemini CLI, then Cline, Windsurf, Aider and Goose. F37 to F41 answer them. For the later names one page each was read, by its matching lines.
9. **Fetched text.** Two documentation sites open each page with a note to agents to use a search service of theirs. It was not followed.

## Which harnesses, and what was not looked at

| Harness | Why | Pages opened |
|---|---|---|
| Claude Code | named by the task; the one that 0.1.0 was started on | skills, cloud sessions, working copies, timers, rules files, subagents, messages between sessions, plugins |
| Codex | named by the task | skills, approvals and sandbox, working copies, scheduled tasks, rules files, subagents, cloud environments, commands |
| GitHub Copilot | the question is about GitHub projects | skills, its command-line reference, its cloud agent, rules files |
| Gemini CLI | publishes its own page on skills | skills, activation, configuration, working copies, subagents |
| Cursor | publishes its own page on skills | the page on skills alone |
| OpenCode | publishes its own page on skills | the page on skills alone |
| Claude on the web and in the desktop app | named in the Director's second note | two help pages, the page on making a skill, Claude Code's page on the desktop app |
| ChatGPT on the web and in the desktop app | named in the Director's second note | the help page on skills, two pages of the documentation |
| Hermes Agent, of Nous Research | the owner's "hermes", as passed on; taken to mean this product | its page on skills |
| OpenClaw | the owner's "openclaw", as passed on | its page on skills |
| Copilot in VS Code | named in the Director's third note | VS Code's page on skills |
| Cline | the Director's third note | its page on skills |
| Windsurf | the Director's third note | its address for skills answers with a redirect to Devin's documentation; that page was read |
| Goose | the Director's third note | its page on skills |
| Aider | the Director's third note | its pages of options, of commands and of conventions, searched for "skill" |

**Not looked at.** No harness was run and no installer, so no finding says what a harness or an installer does. Whether "hermes" means Hermes Agent of Nous Research is the holder's reading of a name; no other product of that name was looked for. Antigravity CLI, which Gemini CLI's site names as its replacement for some users, was not read. Cursor's and OpenCode's pages on sessions, timers and cloud agents were read by an agent and not by the holder, and nothing is cited from them. The desktop and web forms of the harnesses were read only where a finding names them. GitHub Enterprise, GitLab and other hosts were not read. Costs and plans were not read. The live repository on GitHub was not opened.

## The sources

All read at the source by the holder on 2026-12-25. GitHub's documentation pages were fetched through the site's own address for a page's text, `docs.github.com/api/article/body?pathname=`, and are named here by the page's address.

| Key | Address |
|---|---|
| SPEC | `https://agentskills.io/specification.md` |
| IMPL | `https://agentskills.io/client-implementation/adding-skills-support.md` |
| CC-skills | `https://code.claude.com/docs/en/skills.md` |
| CC-cloud | `https://code.claude.com/docs/en/cloud-environments.md` |
| CC-web | `https://code.claude.com/docs/en/claude-code-on-the-web.md` |
| CC-worktrees | `https://code.claude.com/docs/en/worktrees.md` |
| CC-timers | `https://code.claude.com/docs/en/scheduled-tasks.md`, `desktop-scheduled-tasks.md` and `routines.md` beside it |
| CC-memory | `https://code.claude.com/docs/en/memory.md` |
| CC-subagents | `https://code.claude.com/docs/en/sub-agents.md` |
| CC-messages | `https://code.claude.com/docs/en/cross-session-messaging.md` |
| CC-plugins | `https://code.claude.com/docs/en/plugins/components.md` |
| CC-sessions | `https://code.claude.com/docs/en/sessions.md` |
| CX-skills | `https://learn.chatgpt.com/docs/build-skills.md`, to which `developers.openai.com/codex/skills.md` answers with a redirect |
| CX-sandbox | `https://learn.chatgpt.com/docs/agent-approvals-security.md` |
| CX-worktrees | `https://learn.chatgpt.com/docs/environments/git-worktrees.md` |
| CX-timers | `https://learn.chatgpt.com/docs/automations.md` |
| CX-rules | `https://learn.chatgpt.com/docs/agent-configuration/agents-md.md` |
| CX-subagents | `https://learn.chatgpt.com/docs/agent-configuration/subagents.md` |
| CX-cloud | `https://learn.chatgpt.com/docs/environments/cloud-environments.md` |
| CX-cloud-start | `https://learn.chatgpt.com/docs/cloud.md` |
| CX-commands | `https://learn.chatgpt.com/docs/developer-commands.md?surface=cli` |
| GM-skills | `https://geminicli.com/docs/cli/skills.md` |
| GM-activate | `https://geminicli.com/docs/tools/activate-skill.md` |
| GM-start | `https://geminicli.com/docs/cli/tutorials/skills-getting-started.md` |
| GM-config | `https://geminicli.com/docs/reference/configuration.md` |
| GM-worktrees | `https://geminicli.com/docs/cli/git-worktrees.md` |
| GM-subagents | `https://geminicli.com/docs/core/subagents.md` |
| GM-home | `https://geminicli.com/docs/` |
| CU-skills | `https://docs.grok.com/build/agents-window/skills.md`, to which `cursor.com/docs/skills.md` answers with a redirect; the page calls the product "Grok Build" |
| OC-skills | `https://opencode.ai/docs/skills.md` |
| CC-desktop | `https://code.claude.com/docs/en/desktop.md` |
| CL-help | `https://support.claude.com/en/articles/12512180-use-skills-in-claude` |
| CL-help-make | `https://support.claude.com/en/articles/12512198-how-to-create-custom-skills` |
| CL-howto | `https://claude.com/docs/skills/how-to.md` |
| GPT-help | `https://help.openai.com/en/articles/20001066-skills-in-chatgpt` |
| GPT-both | `https://learn.chatgpt.com/docs/skills-and-plugins.md` |
| GPT-controls | `https://learn.chatgpt.com/docs/enterprise/skills.md` |
| HM-skills | `https://hermesagent.com/docs/user-guide/features/skills.md`, to which `hermes-agent.nousresearch.com/docs/user-guide/features/skills.md` answers with a redirect |
| OCL-skills | `https://docs.openclaw.ai/tools/skills.md` |
| VS-skills | `https://code.visualstudio.com/docs/copilot/customization/agent-skills` |
| CLN-skills | `https://docs.cline.bot/customization/skills.md` |
| DV-custom | `https://docs.devin.ai/desktop/devin-local/customizations.md`, to which `docs.windsurf.com/windsurf/cascade/skills` answers with two redirects |
| GS-skills | `https://goose-docs.ai/docs/guides/context-engineering/using-skills/` |
| AD-docs | `https://aider.chat/docs/config/options.html`, `https://aider.chat/docs/usage/commands.html`, `https://aider.chat/docs/usage/conventions.html` |
| GH-skills | `https://docs.github.com/en/copilot/concepts/agents/about-agent-skills` |
| GH-skills-add | `https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills` |
| GH-cli-skills | `https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-skills` |
| GH-cli-ref | `https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference` |
| GH-agent-risks | `https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations` |
| GH-agent-start | `https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/kick-off-a-task` |
| GH-agent-use | `https://docs.github.com/en/copilot/responsible-use/copilot-cloud-agent` |
| GH-instructions | `https://docs.github.com/en/copilot/reference/custom-instructions-support` |
| GH-skill-cli | `https://cli.github.com/manual/gh_skill_install` |
| SK-installer | `https://raw.githubusercontent.com/vercel-labs/skills/main/README.md`, `docs/creating-skills.md` and `docs/commands.md` beside it |
| GH-assign | `https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/assigning-issues-and-pull-requests-to-other-github-users` |
| GH-depends | `https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies` |
| GH-rights | `https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository` |
| GH-rules | `https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets` |
| GH-approve | `https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews` |
| GH-protected | `https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches` |
| GH-merges | `https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges` |
| GH-models | `https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/getting-started/about-collaborative-development-models` |
| GH-visibility | `https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility` |
| GH-archives | `https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives` |
| GH-community | `https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories` |
| GH-releases | `https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases` |
| GIT-ignore | `https://git-scm.com/docs/gitignore` |
| GIT-worktree | `https://git-scm.com/docs/git-worktree` |
| GIT-add | `https://git-scm.com/docs/git-add` |
| GIT-submodules | `https://git-scm.com/docs/gitsubmodules` |
| GIT-branch | `https://git-scm.com/docs/git-branch` |
| PEP-394 | `https://peps.python.org/pep-0394/` |
| PY-windows | `https://docs.python.org/3/using/windows.html` |

## The findings

Each finding says what a source says, names the source by its key, says where it was read, and names the framework's file and line that it bears on. "Kind" is one of: stated wrongly, not provided for, provided for, or a reading of the holder's. The day read is 2026-12-25 and the holder read each named source at the source, unless a finding says otherwise.

### The place, the start and the key

**F1. The place.** The six harnesses read these folders for a project's skills:

| Harness | Project folders its page lists | Source |
|---|---|---|
| Claude Code | `.claude/skills` | CC-skills |
| Codex | `.agents/skills`, from the working folder up to the repository's root | CX-skills |
| Gemini CLI | `.gemini/skills`, `.agents/skills` | GM-skills |
| Cursor | `.agents/skills`, `.cursor/skills`, and "for compatibility" `.claude/skills` and `.codex/skills` | CU-skills |
| OpenCode | `.opencode/skills`, and as "Project compatibility" `.claude/skills`, `.agents/skills` | OC-skills |
| Copilot | `.github/skills`, `.claude/skills`, `.agents/skills` | GH-skills |

- Bears on `README.md:104`, which gives `.claude/skills/arrf` as its one example.
- Kind: not provided for. The example is no place that Codex's or Gemini CLI's page lists. No published file names `.agents/skills`, which five of the six pages list. Sure of the pages; whether Codex reads `.claude/skills` unlisted was not tried.

**F2. The start word.** A person starts a skill by its name in these ways:

| Harness | In the page's words | Source |
|---|---|---|
| Claude Code | `/name`; "The directory name also invokes the skill." | CC-skills |
| Codex | "run `/skills` or type `$` to mention a skill" | CX-skills |
| Cursor | "typing `/` in Agent chat and searching for the skill name" | CU-skills |
| OpenCode | "To load a skill yourself, mention it in your prompt as `@skill-id`." | OC-skills |
| Copilot CLI | "include the skill name in your prompt, preceded by a forward slash" | GH-cli-skills |
| Gemini CLI | none: see F5 | GM-activate |

- Bears on `README.md:104` ("type `/arrf` in your project's main session"), `README.md:114` and `SKILL.md:13`.
- Kind: stated wrongly for a reader on Codex, OpenCode or Gemini CLI, on this reading of the sentence: its "f.ex." covers the folder, and "type `/arrf`" stands without one. For Cursor, Copilot CLI and Claude Code the sentence fits the pages. Sure of the pages; the reading is the holder's, and the reader of the check called it fair and no statement.

**F3. The words after the name.** `SKILL.md:13`, `:15` and `:20` rest on what the owner wrote after the skill's name. Claude Code's page says what becomes of those words: "When no placeholder receives an argument, Claude Code appends them as `ARGUMENTS: <value>`." (CC-skills). Copilot CLI's example puts the name inside a sentence, "Use the /frontend-design skill to create a responsive navigation bar in React." (GH-cli-skills). For Codex, Cursor and OpenCode, what the model receives of the words around the name was not found by these searches.
- Kind: not provided for outside Claude Code. Unsure: a model that sees the whole prompt may well see the words; no page says so.

**F4. The key `disable-model-invocation`.** It is not among the specification's fields, which are `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools` (SPEC). The guide for implementers names it once, as an example of a skill that "has opted out of model-driven activation (e.g., via a `disable-model-invocation` flag)" (IMPL).

| Harness | What its page says of the key | Source |
|---|---|---|
| Claude Code | "Set to `true` to prevent Claude from automatically loading this skill." | CC-skills |
| Cursor | "When `true`, the skill is only included when explicitly invoked via `/skill-name`." | CU-skills |
| OpenCode | "Set to `true` for the same effect as `opencode/autoinvoke: false`", which "only hides the skill from the model's available list" | OC-skills |
| Copilot CLI | "Prevent the agent from automatically invoking this skill. Default: `false`." | GH-cli-ref |
| Codex | the page does not name the key. "By default, the model can select a skill when its `name` matches your task." Its own switch is a second file, `agents/openai.yaml`, with `allow_implicit_invocation: false` | CX-skills |
| Gemini CLI | the page does not name the key. Its switch is `/skills disable <name>` | GM-skills |

- Bears on `SKILL.md:4`, and on `SKILL.md:9`, which is then the one guard on Codex and Gemini CLI.
- Kind: not provided for on two harnesses. Sure that the two pages do not name the key; whether either harness reads it unnamed was not tried. For Copilot's cloud agent, whether it honours the key was not found by these searches.
- Beside it: Claude Code's page says of uploads to claude.ai and of its skills interface for programs, "If you include any field the spec doesn't allow, packaging or upload fails with a hard error instead of ignoring the field" (CC-skills). The key is such a field.

**F5. Gemini CLI gives the person no start by name.** "The `activate_skill` tool is used exclusively by the Gemini agent. You cannot invoke this tool manually." (GM-activate). The model activates a skill "When Gemini identifies a task matching a skill's description", and then "You will see a confirmation prompt in the UI detailing the skill's name, purpose, and the directory path it will gain access to." (GM-skills). The `/skills` command lists, links, disables, enables and reloads (GM-skills).
- Bears on `SKILL.md:9`: "This file is read by a session whose owner started the skill by its name. A session that reads it for any other reason takes no role and asks the owner what is wanted."
- Kind: not provided for. By the letter of `SKILL.md:9`, every reading in Gemini CLI is a reading "for any other reason". Sure that the pages give no start by name; no page says what happens when a person names the skill in a sentence, so this rests on what the pages do not say.
- Beside it: the site's first page says "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026." (GM-home). Antigravity's pages were not read.

**F6. In Cursor a typed skill "attaches to one message".** "Skills can also be manually invoked by typing `/` in Agent chat and searching for the skill name. A skill invoked this way attaches to one message. To keep a skill on for the whole session, use it as a Custom Mode" (CU-skills).
- Bears on `SKILL.md:27` ("The role files rule from here on") and `roles/director.md:13`, which expect a role that lasts the session.
- Kind: a reading of the holder's, unsure. The role is taken by reading files, which stay in the conversation; what "attaches to one message" does to it was not tried.

**F7. The name and the folder.** The specification says of `name`: "Must match the parent directory name" (SPEC). Cursor says the same (CU-skills). The implementers' guide says "Name doesn't match the parent directory name → warn, load anyway" (IMPL). Gemini CLI: "The skill name comes from the `name:` field, not the directory name." (GM-start). OpenCode: "The file path determines the skill ID. The frontmatter `name` is only a display label." (OC-skills). Copilot: "Typically, this matches the name of the skill's directory." (GH-skills-add).
- Bears on `README.md:104`: "Copy it, named `arrf`".
- Kind: provided for. The page tells the person to name the folder. GitHub's page on archives says "The name of the repository is part of the directory structure inside the archive." (GH-archives); the exact name of an unpacked folder was not found on that page.

**F8. In Claude Code the key also stops two other starts.** It "Also prevents the skill from being preloaded into subagents and from running when a session-scoped scheduled task fires with the skill as its prompt." (CC-skills).
- Bears on `roles/director/wake-ups.md:34` and `:35` and on `roles/holding-a-role.md:25`. No published file speaks of a timer that starts the skill.
- Kind: not provided for. Sure of the page; it bears only if a timer's prompt is the skill's name.

**F9. After a compaction, Claude Code puts the skill's file back.** "When the conversation is summarized to free context, Claude Code re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each." and "Claude Code does not re-read the skill file on later turns" (CC-skills). `SKILL.md` has 449 words.
- Bears on `roles/director.md:81` and `roles/holding-a-role.md:20`, which have a holder read its files again after each compaction and do not name `SKILL.md`.
- Kind: provided for on Claude Code by the harness and not by a file. For the other five, not found by these searches. `tasks/arrf-skill.md`, which is not published, holds the belief that the start word is lost after a compaction; this page says otherwise for Claude Code.

### Fetching, updating, pinning

**F10. No published file says how the folder is fetched.** `README.md:104` says "Copy it", and `README.md:106` gives the address. A search of the 37 files for a clone, a download, an installer, a submodule or an update command found none.
- Kind: not provided for. Sure, by the search.

**F11. A clone into a folder inside the person's repository is an embedded repository.** Measured: an outer repository with an inner one at `.claude/skills/arrf`. `git add .` printed "warning: adding embedded git repository: .claude/skills/arrf" and "Clones of the outer repository will not contain the contents of the embedded repository and will not know how to obtain it." `git ls-files -s` showed the folder as one entry of mode `160000`. git's page: "By default, `git add` will warn when adding an embedded repository to the index without using `git submodule add`" (GIT-add), and "The gitlink entry contains the object name of the commit that the superproject expects the submodule's working directory to be at." (GIT-submodules).
- Bears on `README.md:104` and on `roles/director/setup.md:32`, which writes "at which commit where its folder is a checkout" and so expects that the folder may be a checkout. Claude Code's page says of a project's `.claude/skills`: "Commit it so your team gets it too" (CC-skills).
- Kind: not provided for. Sure of the measurement, on git 2.45.1 on Windows.

**F12. `gh skill`, GitHub's own installer.** "Skills are discovered automatically using the `skills/*/SKILL.md` convention", and "Use a SKILL.md suffix to force a one-directory path outside the standard conventions." (GH-skill-cli). The framework's `SKILL.md` stands at the repository's root. The page does not say whether a root `SKILL.md` is found; it was not tried.
- Where it puts a skill: "At project scope, several agents (including GitHub Copilot, Cursor, Codex, Gemini CLI, Antigravity, Amp, Cline, OpenCode, and Warp) share the .agents/skills directory." Default: "The default scope is project, and the default agent is github-copilot".
- Which version: "Latest tagged release in the repository", then "Default branch HEAD". A pin is `@VERSION` or `--pin`. `tasks/going-public.md`, not published, says that the repository has no tag.
- It writes in the folder: "Installed skills have source tracking metadata injected into their frontmatter." This bears on `SKILL.md:11`, "Nothing is written in this folder."
- It "is in public preview and subject to change" and needs GitHub's command-line tool 2.90.0 or later (GH-skills-add).
- Kind: not provided for. Unsure whether the installer takes the repository as it is.

**F13. `npx skills`, the installer of the `skills` package.** Its list of places searched begins "Root directory (if it contains `SKILL.md`)" (SK-installer, `docs/creating-skills.md`). It installs "to the current project by default; pass `-g` for user-wide installs", needs "Node.js >= 22.20", links by default ("Symlink (default)", "`--copy`: Copy files instead of symlinking to agent directories"), pins with `owner/repo@v1.2.3`, keeps a `skills-lock.json`, and "sends anonymous usage telemetry" unless a variable is set (SK-installer).
- Bears on `README.md:104`. No published file names an installer.
- Kind: not provided for. Whether it copies the whole folder, with `roles/`, `Design/`, `templates/` and `tools/`, was not found stated in one sentence and was not tried.

**F14. Two harnesses take a repository's skills as a plugin.** Cursor: "Skills aren't imported on their own. To bring skills in from a GitHub repository, package them in a plugin and publish that plugin through a marketplace", and the repository "needs a `.cursor-plugin/marketplace.json`" (CU-skills). Claude Code: "with no `skills/` directory and no `skills` manifest key, a `SKILL.md` at the plugin root loads as one skill", and a plugin's folder is one where "the path changes when the plugin updates" (CC-plugins).
- Bears on `roles/holding-a-role.md:11` and `templates/directors-sheet.md:11` to `14`, where the sheet says where the framework's folder is: a path that changes with each update.
- Kind: not provided for. The published files hold no plugin file.

**F15. Updating and pinning.** `roles/director.md:15` says "A newer commit is taken up on the owner's yes, after the Director has shown the owner what differs." No published file says how a person or a Director learns that a newer version exists, or how it is fetched. A copy without `.git` has no commit; `roles/director/setup.md:32` provides for that by "where its folder is a checkout", and `VERSION` holds `0.1.0`.
- Sources for what installers do: F12, F13. `tasks/going-public.md`, not published, already lists "a way for a project to learn of a newer version" as after 0.1.0.
- Kind: not provided for, and known to the project.

**F16. A skill in the person's home folder is in no cloud session, and is one copy for all projects.**

| Harness | In the page's words | Source |
|---|---|---|
| Claude Code | `~/.claude/skills`: "All your projects on this machine, but not Cowork or cloud sessions"; "For cloud sessions, you can instead commit the skill to the repository's `.claude/skills/`." | CC-skills |
| Codex | "Skills stored in your repository are available in cloud tasks. Personal skills from your local computer aren't synced to cloud environments." | CX-cloud |
| Cursor | "Grok Build does not copy `~/.agents/skills/` or unsynced local skills to Cloud Agents" | CU-skills |
| Copilot | "Use its setup guide to choose a location rather than assuming that a personal skill is available to an agent running in the cloud." | GH-skills |

- Bears on `README.md:114`, which lists "a skills folder outside the project" as not tried, and on `templates/directors-sheet.md:13`, the line for the path of the framework's folder.
- Kind: not provided for. That one copy changes under every project at once is already an open point in `tasks/arrf-skill.md`, not published.

**F17. The command `python`.** `SKILL.md:25`, `tools/check.py:8` and `tools/report.py:4` to `7` name the command `python`. The first line of `tools/check.py`, `tools/report.py` and `tools/cost.py` is `#!/usr/bin/env python3`. PEP 394: "Some Linux distributions will not provide a `python` command at all by default", "`python3` should run some version of the Python 3 interpreter", and "This PEP deliberately excludes any proposals relating to Microsoft Windows" (PEP-394). Python's page for Windows says a `python3` command "is also included that mimics the `python` command", for its newer installer (PY-windows). Measured on this machine: `python` and `py` answer with Python 3.13.5, and `python3` answers with a note to install from the Store.
- Kind: stated wrongly for a Linux distribution that provides no `python`; right on this Windows machine. Sure of the PEP; which distributions were not looked up.
- Beside it: `README.md:13` says "Python 3 and git" and no version. `tasks/going-public.md`, not published, says Python 3.7 and, for the tests, git 2.28. A search of the published files for either number found none.

**F18. The specification has a field for what a skill needs.** `compatibility`: "Indicates environment requirements (intended product, system packages, network access, etc.)" (SPEC). `SKILL.md` has no such field. OpenCode "accepts portability fields such as `license` and `compatibility` but does not interpret them" (OC-skills).
- Bears on `SKILL.md:2` to `4` and `README.md:13`.
- Kind: not provided for, and small. Known to the project in `tasks/arrf-skill.md`.

### What the role files take for granted

**F19. A fresh clone holds no Director.** The Director's folder and the reports' home are kept out of version control by "a local exclude that needs no commit" (`Design/directors-board.md:104`, `roles/director/setup.md:19`, `Design/directors-report.md:276`). git's page: such patterns "should go into the `$GIT_COMMON_DIR/info/exclude` file" and are for files "specific to one user's workflow" (GIT-ignore). So the folder, the exclude and the reports are in no clone.

| Where | In the page's words | Source |
|---|---|---|
| Claude Code, cloud | "Cloud sessions start from a fresh clone of your repository." For a bundle: "Untracked files are not included" | CC-cloud, CC-web |
| Claude Code, cloud timer | "Each repository you add is cloned on every run." | CC-timers |
| Codex, cloud | "tell Codex which repository to clone" | CX-cloud |
| Copilot's cloud agent | "The environment is destroyed after the session ends, ensuring that no state persists between runs." | GH-agent-use |

- Bears on `SKILL.md:17` and `:18` ("Where no sheet stands, it follows `roles/director/setup.md`"), `SKILL.md:22`, `roles/holding-a-role.md:11`, and `roles/director/wake-ups.md:44`, where a fresh session that a schedule starts "reads the board and the note, writes what it found into the inbox".
- Kind: not provided for. A search of the published files for "cloud" found no file that speaks of a cloud session. `Design/tasks.md:184` says "the roster is read only on the machine that holds it", which provides for a second machine in the task list alone.
- No page says in one sentence that a folder under a local exclude is missing from a clone; it follows from the quotes, and git's page says beside it that patterns "distributed to other repositories via clone" belong in `.gitignore`. Claude Code's page narrows "fresh": inside one cloud session the machine is paused "with its files saved", so the folder is missing at the start of a session and not after each message (CC-cloud, as the reader of the check read it; the holder did not print that sentence).
- A reading of the holder's, not tried: a person who types the start word in a cloud session of a project that has a Director meets `SKILL.md:18`, a new setup.
- Beside it: the line that setup asks for in the rules file (`roles/director/setup.md:33`) is in version control, so a cloud session reads that the project has a Director and finds no folder of one.

**F20. Claude Code keeps a session in its own working copy from writing in the main checkout.** "Claude Code blocks an `Edit`, `Write`, or `NotebookEdit` that targets a path in the main checkout." What stays open: "the command writes files there, such as with `cp` or a shell redirect" (CC-worktrees).
- Bears on `roles/holding-a-task.md:22` (a session changes its own row of the roster), `roles/holding-a-role.md:15` (a line in `.director/inbox.md`), and `Design/directors-board.md:30`.
- Kind: provided for in part. `Design/tasks.md:108` names it for the roster: "a harness that keeps a session inside its own working copy refuses the write", and there and in `roles/holding-a-task.md:22` such a session tells the Director, who writes the row. For the inbox, `roles/holding-a-role.md:15` gives "or by a message where the harness carries one"; no file says what a session does where the write is refused and the harness carries no message.

**F21. Codex's default sandbox.** "In the default `workspace-write` sandbox policy, writable roots still include protected paths: `<writable_root>/.git` is protected as read-only whether it appears as a directory or file. If `<writable_root>/.git` is a pointer file (`gitdir: ...`), the resolved Git directory path is also protected as read-only. `<writable_root>/.agents` is protected as read-only when it exists as a directory." Also: "Codex asks for approval to edit files outside the workspace or to run commands that require network access.", "Non-version-controlled folders: `read-only`", and "By default, the agent runs with network access turned off." (CX-sandbox).
- Bears on `roles/director/setup.md:19` and `Design/directors-board.md:104` (the local exclude is a file under `.git`), `templates/directors-sheet.md:26` and `roles/maker/code.md:11` (a commit writes under `.git`), `roles/holding-a-task.md:22` (a row in the main checkout, written from another working copy), and `roles/director/setup.md:32` ("Where the project is no repository").
- Kind: not provided for. Sure of the page. Unsure what a person meets: no page of Codex's says whether `git commit` works in the default sandbox, or whether a refused write asks for an approval or fails. Whether the Director's own repository under `.director/` counts as protected was not tried. The same lines keep `.agents` read-only, which is where Codex reads a project's skills (F1). `roles/director/setup.md:26` has the Director look for "a rule that says where sessions may write", which is a rule of the project's and not of the harness.

**F22. A working copy that Codex's app makes is on no branch.** "Codex creates worktrees in `$CODEX_HOME/worktrees`." and "The worktree isn't checked out as a branch. It's in a detached HEAD state." (CX-worktrees).
- Bears on `roles/maker/code.md:11` ("A session works on a branch of its own."), `templates/directors-sheet.md:26` ("A session commits on its own branch."), `Design/tasks.md:131` to `137`, and `tools/check.py:266`, which lists unmerged work by `git branch --no-merged`: a commit on no branch is in no such list (GIT-branch: "Only list branches whose tips are not reachable from" the named commit).
- Kind: not provided for. Sure of the page; whether a session there makes a branch on its own was not tried.

**F23. Working copies inside the project's folder.** `tools/check.py:298` leaves out one such folder by name, `worktrees` under `.claude`, which is where Claude Code puts them: "the worktree is created under `.claude/worktrees/<name>/` at your repository root" (CC-worktrees). Gemini CLI's, an experimental feature, are in `.gemini/worktrees/` (GM-worktrees). `tools/check.py:56` skips `.git`, `node_modules`, `__pycache__` and `.venv`.
- Kind: a reading of the holder's from the code: the check would walk a working copy under `.gemini/worktrees` as the project's own files. Not run.

**F24. Timers.** `roles/director/wake-ups.md:34` and `:35` name a timer in the Director's own session and a scheduled task that starts a fresh session; `:39` to `:42` say what the Director builds where the harness has none; `:14` has the owner asked "whether the machine stays awake and the harness stays open".

| Harness | In the page's words | Source |
|---|---|---|
| Claude Code, in the session | "Tasks are session-scoped." | CC-timers |
| Claude Code, desktop | "starts a fresh session when a task is due"; "Tasks only run while the desktop app is running and your computer is awake." | CC-timers |
| Claude Code, cloud | "Each repository you add is cloned on every run." | CC-timers |
| Codex, desktop app | "Keep the computer on and the app running when a scheduled task needs local files." | CX-timers |
| Codex CLI | "Codex CLI doesn't provide the Scheduled management interface." | CX-timers |
| Copilot CLI | `/every` and `/after` schedule "for the current session" | GH-cli-ref |

- Kind: provided for. The file's kinds fit what the pages describe, and it has a way for a harness with no timer. The one thing no file provides for is the cloud timer, by F19. For Gemini CLI no timer was found by these searches: the holder's search of its page of settings (GM-config) for "schedul" and "cron" printed no line.

**F25. A background command that ends.** `roles/director/wake-ups.md:32`: "A session or a command that the Director started gives it a turn when it ends." Gemini CLI's setting `tools.shell.backgroundCompletionBehavior`: "'silent' (default): quietly exits in background. 'inject': automatically returns output to agent. 'notify': shows brief message in chat." (GM-config).
- Kind: stated wrongly for Gemini CLI at its default. The same line of the file has the Director check "for each thing it waits on that its report ends in something that wakes it", which catches it where the Director checks. For Claude Code and Codex, a sentence on a turn when a background command ends was not found by these searches.

**F26. "The file that all your sessions load" is more than one file where two harnesses work in a project.** Claude Code: `CLAUDE.md`, and "By default, Claude reads `AGENTS.md` only when you have no `CLAUDE.md` in your working directory or above it." (CC-memory). Codex: `AGENTS.md`, from the project's root down, to "32 KiB by default" (CX-rules). Copilot's cloud agent and CLI: "Agent instructions (using `AGENTS.md`, `CLAUDE.md` or `GEMINI.md` files)" (GH-instructions).
- Bears on `README.md:120` and `roles/director/setup.md:33` ("one line in the rules file that every session loads").
- Kind: not provided for where a project is worked in by two harnesses; provided for with one.

**F27. Where the files say "where the harness" has a thing, the pages bear the caution out.** A list of live sessions and a message between sessions: Claude Code has both, "Claude discovers the target with `ListAgents` and sends with `SendMessage`" (CC-messages); for the other five none was found by these searches (leads, not read by the holder). A session's name: Claude Code and Codex give the person a `/rename` (CC-sessions, CX-commands); a way for a session to name itself was not found by these searches. Subagents: Claude Code, "a subagent can spawn subagents of its own, up to three layers below the main conversation" (CC-subagents); Codex, "Current Codex releases enable subagent workflows by default." (CX-subagents); Gemini CLI, "subagents **cannot** call other subagents" (GM-subagents).
- Bears on `roles/director/setup.md:25` ("where the harness lists them"), `roles/holding-a-role.md:15` ("where the harness carries one"), `:22` ("where the harness lets a session name itself") and `:25`.
- Kind: provided for. Each of these lines has a way without the thing.

### GitHub

**F28. No published file speaks of a remote, a pull request, a fork, a branch rule or a run of checks on GitHub.** A search of the 37 files for those words found none. What the files have: a merge and a push each need the owner's yes (`templates/directors-sheet.md:26`, `roles/director.md:62`, `README.md:75`), a question at setup, "May sessions commit on their own branches, and who merges and pushes?" (`roles/director/setup.md:49`), and one column on an issue tracker (`Design/tasks.md:26` to `35`).
- Kind: not provided for. Sure, by the search.

**F29. The cloud forms of three harnesses hand work back by a push or a pull request.**

| Harness | In the page's words | Source |
|---|---|---|
| Claude Code, cloud | "Cloud sessions need access to your GitHub repositories to clone code and push branches." Timers: "Claude pushes its work to a branch prefixed with `claude/` unless your prompt directs it to push to another branch. To control which branches a run can push to, use branch protection rules or rulesets on GitHub." | CC-web, CC-timers |
| Copilot's cloud agent | "a new `copilot/` branch is created for Copilot, and the agent can only push to that branch"; "Assigning an issue always creates a pull request." | GH-agent-risks, GH-agent-start |
| Codex, cloud | "commit or open a pull request when you're ready". Which branch is pushed was not found by these searches | CX-cloud-start |

- Bears on `templates/directors-sheet.md:26`: "A session commits on its own branch. A merge and a push each need the owner's own yes." and on `roles/director.md:62`.
- Kind: not provided for. In a cloud session the push is how the harness works, and no file says whether the owner's start of such a session is that yes.

**F30. Where a rule asks for a pull request, the merge is an act on GitHub.** "You can require that all changes to the target branch be associated with a pull request." and, with required reviews, "collaborators can only push changes to a branch via a pull request that is approved by the required number of reviewers with write permissions." (GH-rules). "Pull request authors cannot approve their own pull requests." (GH-approve). Copilot's agent "cannot approve or merge a pull request", and GitHub "Prevents the user who asked Copilot cloud agent to create a pull request from approving it." (GH-agent-risks). By default a branch protection rule's limits "don't apply to people with admin permissions to the repository" (GH-protected).
- Bears on `templates/directors-sheet.md:26` and on `roles/reviewer.md`, where no line speaks of a review on GitHub.
- Kind: not provided for. A reading of the holder's: sessions that work under the owner's one account are one author to GitHub, so a Reviewer's session cannot give the approval that such a rule counts. Not tried.

**F31. A squash or a rebase on GitHub makes new commits.** "When you select the **Squash and merge** option on a pull request, the pull request's commits are squashed into a single commit." (GH-merges). git lists a branch as unmerged when its tip is "not reachable from" the named commit (GIT-branch).
- Bears on `roles/maker/code.md:13` and `:14` (evidence "at the commit that the evidence names"; "the commit that closes the task, which is the last of the work") and on `tools/check.py:266`.
- Kind: a reading of the holder's: after a squash the commit that the evidence names is not on the main line, and the work's branch stays in the check's list of unmerged branches. Sure of the two pages; the check was not run on such a case.

**F32. The column on an issue tracker, held against GitHub's issues.** `Design/tasks.md:31` to `35`.

| The file's cell | What GitHub's page says | Source |
|---|---|---|
| "The one the issue is assigned to", for "At most one holder" | "Both issues and pull requests support up to 10 assignees." An assignee is a GitHub user; Copilot can be one | GH-assign, GH-agent-start |
| "A link to the issue that blocks it" | "Issue dependencies let you define issues that are blocked by, or blocking, other work." | GH-depends |
| "The newest comment", for where it stands | Copilot's agent "does not see comments added after assignment" | GH-agent-start |
| "The closed issue, which nobody edits" | A collaborator may "Create, assign, close, and re-open issues" and "Create, edit, and delete comments". A sentence that a closed issue cannot be edited was not found by these searches | GH-rights |

- Kind: provided for as a custom and not as a thing GitHub holds anyone to. A reading of the holder's: several sessions under one account are one assignee, so "seen by every session before it starts work" tells a session that the owner holds the issue and not which session.

**F33. What changes when a private repository is made public.** "The code will be visible to everyone who can visit GitHub.com.", "Anyone can fork your repository.", "All push rulesets will be disabled.", "Your changes will be published as activity." (GH-visibility).
- Bears on `Design/directors-board.md:32` ("The folder is private. It holds the owner's words, which a public repository does not publish.") and `Design/directors-report.md:276`. Both hold, since neither folder is in version control.
- Kind: provided for, for the board and the reports. The task files are in version control (`Design/tasks.md:131`) and so are published with a public repository; a search of `Design/tasks.md` for "public" found no line on it.

**F34. GitHub's list of what a public project should hold.** "The community profile checklist checks to see if a project includes recommended community health files, such as README, CODE_OF_CONDUCT, LICENSE, or CONTRIBUTING, in a supported location." (GH-community). The published files hold `README.md` and `LICENSE`, and no file on contributing, on conduct, on reporting a security fault, and no `.github` folder.
- Kind: not provided for. No published file says where a person reports a fault in the framework or offers a change.

**F35. Releases and tags.** "GitHub will automatically include links to download a zip file and a tarball containing the contents of the repository at the point of the tag's creation." (GH-releases). `VERSION` holds `0.1.0`. `README.md:106` says "Commits named on this page are from the working history, which is not published", which tells a reader that those commits cannot be looked up.
- Kind: provided for in the page's words. That the repository has no tag is known to the project (`tasks/going-public.md`, not published) and bears on F12 and F13, where a pin is a tag or a commit.

### What the page leaves the reader to guess

**F36. Things a person needs at the start that `README.md` does not say.** Each is a search of the 37 files that found no line.

1. Where the folder goes for a harness other than Claude Code (F1).
2. What is typed where `/arrf` is not the start (F2), and that on one harness nothing is typed (F5).
3. How the folder is fetched, and that a clone inside the project is a repository inside a repository (F10, F11).
4. How a newer version is found and taken (F15).
5. How the framework is taken out of a project: the Director's folder, the reports' home, the lines in the local exclude and the line in the rules file. A search for "uninstall" and "remove the framework" found none.
6. Which Python and which git, by number (F17).
7. That a cloud session and a second machine have no Director's folder (F19).
8. Where a fault is reported (F34).

- Bears on `README.md:104` to `122`.
- Kind: not provided for. Sure, by the searches.

### Harness by harness

Added after the Director's three notes. For each named product: where its page says a skill goes, how its page says one is put there, how a person starts it by name, and what its page says of the key in `SKILL.md:4`. All bear on `README.md:104`. Read 2026-12-25 at the source by the holder, by the matching lines of one page each unless a row names more. Nothing was installed or run.

**F37. The table.**

| Product | In a project | For the person | How its page puts a skill there | Start by name | The key `disable-model-invocation` | Source |
|---|---|---|---|---|---|---|
| Claude Code, also the Code tab of Claude's desktop app | `.claude/skills/<name>/` | `~/.claude/skills/<name>/` | the folder is copied or linked; or a plugin | `/name`; in the desktop app "type `/` in the prompt box" | documented | CC-skills, CC-desktop |
| Claude on the web, and chat and Cowork in the desktop app | no folder | the account's skills | "Package your skill folder as a ZIP file.", then "Plugins" in the sidebar, "Add", "Upload plugin"; where the sidebar still has "Customize": "Customize > Skills" | none found on these pages; of the built-in skills the page says "Claude determines when each skill is needed based on your request" | an upload takes the specification's six fields alone: see F38 | CL-help, CL-help-make, CL-howto |
| Codex CLI, its editor extension, and Codex in ChatGPT's desktop app | `.agents/skills`, from the working folder up to the repository's root | `$HOME/.agents/skills` | the folder is copied or linked; "`$skill-installer`", and "You can also prompt the installer to download skills from other repositories."; for others, "prefer plugins" | `/skills` or `$name`; in ChatGPT "type `@` to select a skill" | not named; its own switch is `agents/openai.yaml` | CX-skills |
| ChatGPT on the web | no folder | the account's or the workspace's skills | "Go to Skills, select Add, then select Upload from your computer", for "eligible ChatGPT Business, Enterprise, Healthcare, and Edu users"; see F40 | "type `@` to select a skill" | not found on these pages | GPT-help, CX-skills |
| OpenCode | `.opencode/skills`; also `.claude/skills`, `.agents/skills` | `~/.config/opencode/skills`; also `~/.claude/skills`, `~/.agents/skills` | the folder is copied; a web address with an `index.json` is "Loaded as an HTTP catalog" | `@skill-id`, where "The file path determines the skill ID" | documented: hides the skill from the model's list | OC-skills |
| Hermes Agent | `<project-root>/.hermes/skills/`, `<project-root>/.agents/skills/`, loaded only after `hermes skills trust` | `~/.hermes/skills/`; more folders by `external_dirs` | `hermes skills install <owner/repo/skill>`, or the address of a `SKILL.md`; see F39 | "Every installed skill is automatically available as a slash command", f.ex. `/github create a PR for the auth refactor` | not named on the page | HM-skills |
| OpenClaw | `<workspace>/skills`, `<workspace>/.agents/skills`; "It does not load skills from a parent repository." | `~/.agents/skills`, `~/.openclaw/skills` | `openclaw skills install git:owner/repo@ref`, or a local folder with `--as`; "Git and local installs need `SKILL.md` at the source root." | "the picker, its generated command name, or `/skill <slug>`"; also `$name` inside a sentence | documented: "Keep the skill out of the agent's normal prompt. Still a slash command when `user-invocable`." | OCL-skills |
| Cursor, whose pages now say "Grok Build" | `.agents/skills`, `.cursor/skills`; also `.claude/skills`, `.codex/skills` | `~/.agents/skills`, `~/.cursor/skills` | the folder is copied; from a GitHub repository only inside a plugin (F14) | `/`, then the name | documented | CU-skills |
| GitHub Copilot: its command line and its cloud agent | `.github/skills`, `.claude/skills`, `.agents/skills`; "Supported locations depend on the surface." | `~/.copilot/skills`, `~/.agents/skills` | the folder is copied; `gh skill install OWNER/REPOSITORY SKILL` (F12) | `/name` in the command line | documented for the command line | GH-skills, GH-skills-add, GH-cli-skills, GH-cli-ref |
| GitHub Copilot in VS Code | not printed by the holder's search of the page | the same | the same | "Type `/` in the chat input field to see available skills and prompts, and select a skill to invoke it." | documented, beside `user-invocable` | VS-skills |
| Gemini CLI | `.gemini/skills`, `.agents/skills` | `~/.gemini/skills`, `~/.agents/skills` | `gemini skills install <address of a git repository>`, with `--scope user` or `workspace`; `/skills link` | none (F5) | not named | GM-skills |
| Cline | `.cline/skills/`, `.clinerules/skills/`, `.claude/skills/` | `~/.cline/skills/` | the folder is made or copied | "Type `/` in chat to open command suggestions", then the skill | not printed by the holder's search of the page | CLN-skills |
| Windsurf, whose address now leads to Devin's pages | `.devin/skills/<name>/`; "`.agents/skills/` and the legacy `.windsurf/skills/` are also read" | `~/.config/devin/skills/<name>/`; `~/.agents/skills/` | the folder is made or copied | "You can also invoke a skill by name with `/skill-name`" | not printed by the holder's search of the page | DV-custom |
| Goose | `.agents/skills/`; also `.goose/skills/`, `.claude/skills/` | `~/.agents/skills/`; also `~/.claude/skills/` | a `SKILL.md` "inside a named subdirectory" | in its command line `/skills <name>`; or asking for the skill by name in a sentence | not looked for | GS-skills |
| Aider | no skills were found by these searches: its pages of options and of commands do not hold the word. A file of rules is read with `--read` or `/read` | | | | | AD-docs |

- Kind: not provided for, for every row but the first. Sure that each cell is on its page; a cell says nothing of what the product does.
- Across the rows: `.agents/skills` is a project's place in nine of them, `.claude/skills` in six. A typed `/name` starts a skill in seven, and in OpenClaw as a generated command; Codex, ChatGPT, OpenCode and Goose have another form, and Gemini CLI and Claude on the web none.
- OpenClaw's "workspace" is the folder its own agent works in, in the page's example `~/.openclaw/workspace`, and no repository of the person's. Whether it is pointed at one was not read.

**F38. Claude on the web takes a skill by upload, and an upload refuses the key.** Claude Code's page lists what "claude.ai skill uploads" accept: "`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`", and says "If you include any field the spec doesn't allow, packaging or upload fails with a hard error instead of ignoring the field" (CC-skills). The help pages say "The ZIP should contain the skill folder as its root (not a subfolder).", "Ensure the folder name matches your skill's name.", and that skills there need "code execution to be enabled" (CL-help-make, CL-help). The plans named are "Free, Pro, Max, Ultra, Team, and Enterprise" (CL-help).
- Bears on `SKILL.md:4`, and on `README.md:17`: "It needs a harness with several sessions on one project that read files and run commands."
- Kind: not provided for. By Claude Code's page the published `SKILL.md` is refused as it stands; not tried. A reading of the holder's: a chat on the web has no project folder and no git, so what `README.md:17` asks for is not there, whatever the upload does.
- Claude's desktop app is two things here. Its Code tab is Claude Code: "Local sessions load your personal skills from `~/.claude/skills/`." Cowork there "sources its skills, plugins, and connectors from" the account (CC-desktop).

**F39. Hermes Agent's install from GitHub copies part of a folder.** "Third-party URL and GitHub installs include `SKILL.md` plus the exact local files it references under `references/`, `templates/`, `scripts/`, `assets/`, and `examples/`. Unreferenced repository files are not copied." (HM-skills).
- Bears on `SKILL.md:15` to `23`, which send the session to files under `roles/`, and on `SKILL.md:25`, which names a file under `tools/`. Of the framework's folders only `templates/` is in that list.
- Kind: not provided for. Sure of the sentence. Whether a folder copied by hand into `~/.hermes/skills/` or into a project's `.hermes/skills/` is read whole was not found stated and not tried.
- Beside it, of the person's own folder: "The agent can modify or delete any skill." A project's skills are another matter: "autonomous skill maintenance (the curator) never modifies them" (HM-skills). Both bear on `SKILL.md:11`, "Nothing is written in this folder."
- Beside it: "Hermes does **not** auto-load them from arbitrary cloned repos"; the person runs `hermes skills trust` once for a project (HM-skills).

**F40. ChatGPT: a skill by itself and a skill inside a plugin are in different places.** "Standalone skills are available in the ChatGPT desktop app, Codex CLI, and IDE extension. Skills bundled in plugins are also available in ChatGPT on the web, desktop, and mobile." (CX-skills). The help page gives an upload, "Go to Skills, select Add, then select Upload from your computer", says "Skills are available to eligible ChatGPT Business, Enterprise, Healthcare, and Edu users", and "When you upload a skill, ChatGPT scans it before it becomes available." (GPT-help). "ChatGPT workspace controls don't install local filesystem skills or plugins." (GPT-controls).
- Bears on `README.md:104` and `:17`.
- Kind: not provided for. The two pages do not say in one place whether an uploaded skill is used in a chat on the web by a person on a plan the help page does not name; not found by these searches. What an upload does with a key outside the specification was not found. The same reading as in F38 holds for a chat with no project folder.

**F41. OpenClaw's install from a git repository fits a `SKILL.md` at the root.** "Git and local installs need `SKILL.md` at the source root." and "`openclaw skills update` covers ClawHub installs only, so reinstall Git and local skills to update them." (OCL-skills).
- Bears on F12, where GitHub's own installer looks under `skills/*/` first, and on F15.
- Kind: provided for by how the repository is laid out; not tried. Whether the folders beside `SKILL.md` come with it was not found stated.

**Where the reading stopped.** Every name of the three notes has a row. For Cline, Windsurf, Goose, Aider and Copilot in VS Code one page was searched for the place, the start and the key, and nothing else of their documentation was read. For Hermes Agent and OpenClaw the page on skills alone was read: nothing on their sessions, timers or folders outside version control. The install commands were read and none was run.

## What the findings leave open

1. What any harness other than Claude Code does with this skill. Every such finding is from a page.
2. Whether Codex or Gemini CLI reads `disable-model-invocation` without naming it.
3. Whether `gh skill install` takes a repository whose `SKILL.md` is at the root, and whether either installer copies the folders beside `SKILL.md`.
4. What a session in Codex's default sandbox meets when it writes the local exclude or commits.
5. Whether a role taken in Cursor by a typed skill lasts beyond one message.
6. Which branch Codex's cloud pushes, and whether it asks before it does.
7. Whether an upload of the published `SKILL.md` to Claude on the web is refused, as Claude Code's page says it would be.
8. Whether any installer of F37 brings the folders beside `SKILL.md`.

## What was not checked

1. No page was read whole. A quote may be narrowed by a sentence that the pattern did not print.
2. The agents' reports on Cursor's and OpenCode's sessions, timers and cloud agents, on Copilot in VS Code, and on GitHub's project boards were not read at the source and are cited nowhere.
3. The fifth agent's report, on Codex, came after the findings were written. No finding was changed by it, and nothing is cited from it.
4. The live repository on GitHub, its settings and its page were not opened. What `tasks/going-public.md` says of it was taken as it stands.
5. The published files were read at commit `63f8f6b`. Branches of other sessions that change `README.md` were not read.

## What the project already knows

From `tasks/arrf-skill.md` and `tasks/going-public.md`, neither published: that no key says git and Python are needed; that a copy in a person's skills folder changes under every project at once; that a skills folder outside the project is not tried; that a way to learn of a newer version waits until after 0.1.0; that the repository has one branch, one commit and no tag.

## Leads

Not read at the source by the holder, or read and not followed.

1. An agent's report says that Copilot in VS Code requires the name to match the folder and that a skill with a bad name fails to load without a word. The holder's search of VS Code's page did not print that sentence.
2. An agent's report says that Claude Code installs a plugin "straight from its git repository" by address, and that a pin there is a tag or a full commit hash.
3. An agent's report says that Claude Code's cloud sessions offer no manual mode of permissions, so a push there asks nobody.
4. An agent's report says that OpenCode's notes of release name scheduled prompts, and that its page for them answers "not found".
5. Antigravity CLI, named as Gemini CLI's replacement, publishes its own pages.
6. The implementers' guide says "Consider gating project-level skill loading on a trust check" (IMPL): a harness may not load a skill from a project that the person has not marked as trusted.
7. The agent on Codex read Codex's public source code and reports that the reader of a skill's first lines takes `name`, `description` and one key under `metadata`, and passes over any other key without an error. If so, `disable-model-invocation` does nothing in Codex and breaks nothing (bears on F4). Code, read through a tool that summarises; not opened by the holder.
8. The same agent reports from the same code that the words around `$name` stay in the message as they were written (bears on F3), and that a plain `$name` is passed over when it fits more than one skill.
9. The same agent reports that Codex has a bundled skill that installs a skill from a GitHub repository by `--repo` and `--path` or by an address, with `--ref` (by default `main`), that it stops where the folder already stands, and that Codex's pages name no command that updates a skill (bears on F12, F13, F15).
10. The same agent reports that Codex's sandbox page names `.codex` beside `.git` and `.agents` as protected, and a flag `--add-dir` and a setting `writable_roots` that add folders a session may write in (bears on F21).
11. The same agent reports that Codex reads `CLAUDE.md` only where a setting names it as a fallback (bears on F26).

## The check by another reader

Done 2026-12-25, after F1 to F36 were written and before F37 to F41. A subagent with no part in the study was given five findings as claims, each with its addresses and its lines of the framework, and not the study or its argument. It fetched the pages itself, read the local lines, and was asked beside the five for whatever else it noticed.

| Finding | The reader's word | What it added |
|---|---|---|
| F2, the start word | holds | Every quote stands word for word. That the sentence speaks for any harness is "a fair reading, not a statement". Copilot's command line fits the sentence as written |
| F4, the key | holds | The key is in none of the specification, Codex's page and Gemini CLI's page, and Copilot's row stands word for word |
| F5, no start by name in Gemini CLI | holds as "the pages document no such way" | It read four more pages of that site and found no command, mention or flag that starts a skill by name. No page says what a named skill in a sentence does |
| F19, a fresh clone | holds in part | The four quotes stand; the conclusion is drawn from them and stated on no page. Inside one cloud session of Claude Code the machine is paused with its files saved. Its search of the published files for "cloud" found no line |
| F21 and F22, Codex's sandbox and working copies | holds | No page says whether a commit works there. The app has a button with which the person turns such a working copy into a branch |

The narrowings are written into F2, F5, F19 and F21. The reader changed no finding's kind. It did not see F37 to F41, which no second reader has held.

---
title: Narrowings of the study of harnesses and GitHub, after a second reader held five findings
status: written 2026-12-25 20:32 and 20:33 by the study's holder; moved here word for word by the Director the same day, since the study is frozen
changes: append
---

# Narrowings of the study of harnesses and GitHub, after a second reader held five findings

The study is `harnesses-and-github.md`, and it stands as it was first written. Its holder wrote each line below into the study on 2026-12-25, beside the finding that it narrows, after a second reader had held F37 to F41 against their pages. A frozen file takes no line inside it, so the Director moved the lines here, word for word and in the study's order. Each heading names where the lines stood. Where a line says "above", "beside" or "the cell", it speaks of that place in the study. No finding of the study is changed by a line here unless the line says so.

The study's task ended 2026-12-25; its page stands at `tasks/done/harness-and-github-study.md`.

## In "The hand-back"

9. **Narrowed 2026-12-25 20:32.** A second reader held F37 to F41 and found no claim wrong. The narrowings stand beside F4, F7, F37, F38, F39, F40 and F41, each under the word "Narrowed". The ones that change what a person is told: OpenCode's start is `@` and the folder's name; Claude's two pages disagree on the fields an upload takes; Hermes Agent's page has a second sentence on what an install fetches, and no example for a `SKILL.md` at a repository's root; ChatGPT's help page names four plans and no file; OpenClaw's command-line page says a `SKILL.md` at a workspace's root is moved into a folder of its own first.

## In "The sources"

| Key | Source |
|---|---|
| OCL-cli | `https://docs.openclaw.ai/cli/skills.md`, read 2026-12-25 20:32 |

## Beside F4

- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: Codex's page says "**Implicit invocation:** By default, the model can select a skill when its `name` matches your task." and "Starting in version 0.176.0, Codex CLI omits skill descriptions from the model's initial skill list by default." (CX-skills). So in Codex the sentence of the description in `SKILL.md:3`, "It is used only when the owner asks for it by its name", is by the page not before the model when it chooses. Bears on `SKILL.md:3`, `:4` and `:9`. Sure of the page; not tried.

## Beside F7

- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: three more pages speak of the name and the folder. OpenCode names "a match between `name` and the directory" among what "V2 currently does not enforce" (OC-skills). OpenClaw, of `name`: "Unique slug: lowercase letters, digits, hyphens. Match the directory name.", and of `description`: "One line, under 160 characters." (OCL-skills); the description in `SKILL.md:3` measures 143 characters. Claude's help page calls `name` "A human-friendly name for your skill (64 characters maximum)", with the example "Brand Guidelines", and says beside it "Ensure the folder name matches your skill's name." (CL-help-make).

## Beside F37

Narrowed 2026-12-25 20:32, row by row, after a second reader held F37 to F41 and the holder held each point at the page. No cell above is changed.
- The row of Claude on the web. The second way is longer than the cell gives it: "If you still see Customize in your sidebar, go to Customize > Skills, click the "+" button, click "+ Create skill," then select "Upload a skill."" (CL-help). Of a start by name the pages give no typed form; under what to do when a skill is not used the page says "Try being more explicit in your request (e.g., "Use my brand guidelines skill to create a presentation")." (CL-help). A slash is named there for other products alone.
- The two rows of ChatGPT. The help page names four plans and no others: the words Free, Plus, Pro and Team are not on it. It reaches the upload by "In the sidebar, select Plugins" and the "Plugin Directory". It never says what is uploaded: the words "zip", "folder" and "SKILL.md" are not on it. It says beside the plans: "Skills can also be supported in Codex and other OpenAI products. Availability, installation, and syncing can differ by product and surface." (GPT-help).
- The row of OpenCode. The id is the folder's name and not `name`: "The file path determines the skill ID. The frontmatter `name` is only a display label.", and the page's table gives `<source>/git-release/SKILL.md` the id `git-release` (OC-skills). So the start there is `@` and what the person called the folder. The search goes further than a repository: "OpenCode searches from the current directory to the filesystem root and includes matching directories at every level." Bears on `README.md:104`, "named `arrf`".
- The row of Hermes Agent. The form `<owner/repo/skill>` is the holder's and not the page's. The page writes "`hermes skills install <identifier>`" and "a GitHub `owner/repo/skill` identifier"; its examples are `openai/skills/k8s` and `vercel-labs/json-render/json-render-react`. No example on the page installs from `owner/repo` alone, which is the case of a `SKILL.md` at a repository's root: none was found by a search of the page for that form (HM-skills). A project's folders are read "When you launch Hermes inside a git checkout".
- The row of OpenClaw. The table's fourth place is "`<state-dir>/skills`", named "Managed / local skills". `~/.openclaw/skills` is on the page as where `--global` installs: "`--global` installs to `~/.openclaw/skills` for all local agents, subject to allowlists." One home path falls away: "When `OPENCLAW_STATE_DIR` is not `~/.openclaw`, `~/.agents/skills` is not loaded." The sentence on a parent repository follows one about a session that runs "in a different workspace" (OCL-skills).

## Beside F38

- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: the sentence on the hard error covers three ways and not the upload alone. The table's row reads "claude.ai skill uploads, the Skills API, and packaging with `package_skill.py` from [anthropics/skills]", the sentence says "packaging or upload", and its example is "Unexpected key(s) in SKILL.md frontmatter: argument-hint. Allowed properties are: allowed-tools, compatibility, description, license, metadata, name" (CC-skills).
- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: Claude's two pages do not agree on the fields. The help page lists under "Optional metadata fields" a field that is not among the six: "dependencies: Software packages required by your skill." (CL-help-make). So that an upload refuses `SKILL.md:4` rests on Claude Code's page alone; the help pages do not say it. Less sure than the finding first read.
- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: the help pages write the file's name in small letters, "skill.md", throughout, and one of the upload's errors is "Missing required skill.md file" (CL-help-make, CL-help). The page's "Example skill.md" shows a heading "## Metadata" over `name:` and `description:`, while its text says the file "must start with a YAML frontmatter". Whether an upload takes the file under the name `SKILL.md` is not said in so many words on the help pages; Claude Code's page writes `SKILL.md`. Not tried.
- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: of the personal folder and the account: "Claude Code downloads synced skills and never uploads them." (CC-skills). A skill in `~/.claude/skills/` reaches the web and Cowork by the upload alone.

## Beside F39

- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: a second sentence of the page reads otherwise. In its part on a repository that is added as a tap, it says: "Subdirectories like `references/`, `templates/`, `scripts/`, `assets/` are downloaded alongside `SKILL.md` at install time." (HM-skills). That reads as whole folders and not only the files that `SKILL.md` names, and it leaves out `examples/`. On either sentence, of the framework's folders only `templates/` is named. Which of the two holds for which install was not found stated.
- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: whether a folder copied by hand is read whole is not on the page; the second reader did not find it either, nor on the same site's page on making skills, by a search for the words. The nearest sentence is of another matter: "A skill you copied in by hand is refused only when its files are identical to a listed hash." (HM-skills).
- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: beside it, and bearing on F13: "Hermes does not source skills from the `skills.sh` directory or ClawHub." (HM-skills).

## Beside F40

- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: the help page names the four plans and no others, and never says what file is uploaded (see the rows of ChatGPT under F37). So whether the published folder, zipped or not, is what that upload takes is not on these pages. The first page places a skill by itself in the desktop app, Codex CLI and the extension; the help page describes an upload in ChatGPT for the four plans; the two are not brought together on either page.

## Beside F41

- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: the command-line page says more of where the source may stand: "Git and local skills need a `SKILL.md` with a description at the source root, no larger than `skills.limits.maxSkillFileBytes`. The source must not contain the destination `skills/` directory; if `SKILL.md` is at your workspace root, move the skill into its own folder first. npm packages and zip files are not supported." (OCL-cli). The published files hold no folder `skills/`. A reading of the holder's: a person who makes the framework's folder itself the workspace has a `SKILL.md` at the workspace's root, which this sentence speaks against.
- Narrowed 2026-12-25 20:32, after a second reader held F37 to F41 and the holder held each point at the page: what a git install copies beside `SKILL.md` is on neither page; the second reader did not find it either. The nearest sentences: "Use `{baseDir}` in the body to reference files in the skill directory", and of the tool `skills_read`, "Reads a companion file, for example `references/workflow.md`. Local Gateway skills only" (OCL-skills). The finding's kind stays as written; "provided for" covers where `SKILL.md` stands and nothing else.

## After "The check by another reader"

#### The second reader, on F37 to F41

Added 2026-12-25 20:32. After the study was committed at `8e79dcb`, the Director had a subagent with no part in the study hold F37 to F41 against their pages, as claims with their addresses and without the study or its argument. Its report stands word for word in the Director's folder, at `.director/critique/harness-study-f37-f41-fresh-reader.md` of the main checkout. The Director asked for its points as narrowings. The holder then read each point at its page, on the same day, before writing it.

| Finding | The reader's word | Where the narrowing stands |
|---|---|---|
| F38 | holds; the second upload path holds in part | beside F38, and the row of Claude on the web under F37 |
| F39 | the sentence holds word for word; the form of the identifier holds in part; whether a hand-copied folder is read whole was not found | beside F39, and the row of Hermes Agent under F37 |
| F40 and the rows of ChatGPT | holds; the plans hold in part | beside F40, and the rows of ChatGPT under F37 |
| F41 and the row of OpenClaw | holds; the places hold in part; what a git install copies was not found | beside F41, and the row of OpenClaw under F37 |
| the row of OpenCode | holds | the row of OpenCode under F37 |
| the row of Codex | holds | beside F4 |

One of the reader's sentences the holder did not find and did not write: an install example `owner/repo/skills/my-workflow` on Hermes Agent's page, and "Enable the skill in your skills list." on Claude's help page; neither search of the holder's printed them, and neither narrowing rests on them.

Corrected 2026-12-25 20:33, after the task's page was moved: the sentence above is wrong for the first of the two. The holder's search had been cut after twelve lines. Searched again without a cut, the page holds the line `hermes skills install owner/repo/skills/my-workflow`, in its part on taps (HM-skills). It is a path inside a repository; that no example installs from `owner/repo` alone stands, by a count over the whole page. The second sentence was again not found in those words; the page has "You can enable example skills and upload your own from your skills list." (CL-help).

Left out of the reader's "What else I noticed", as bearing on no finding: what the owners of an Enterprise plan switch on, Hermes Agent's rate limit, its `--name` and its `platforms`, how Codex's page labels `agents/openai.yaml`, OpenCode's sample of ten file paths, and OpenClaw's sentence on Codex's own folder. That Claude Code's table has no row for a `SKILL.md` at a repository's root is F1 and F10 already.

With this, the last sentence of the part above, that no second reader has held F37 to F41, is no longer so.

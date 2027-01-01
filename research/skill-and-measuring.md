---
title: The skill, and how a framework of roles is measured, held against what is written elsewhere
status: first pass by an agent that holds no role, 2026-12-25; not checked by a second reader
changes: frozen
---

# The skill, and how a framework of roles is measured, held against what is written elsewhere

Half (a) is the skill, half (b) is the measuring.

## What others do

**(a) Three ways of reaching a project are in use.**

1. *A skill folder.* The open format asks for a folder with a `SKILL.md`. Its `name` "must match the parent directory name", and file references are kept "one level deep" [2], because a model "might partially read files when they're referenced from other referenced files" [3]. Claude Code replaces `${CLAUDE_SKILL_DIR}` in a skill's text with the folder's absolute path [1].
2. *A plugin from a marketplace.* Claude Code copies the plugin into a cache folder named by its version, which is the commit where no version field is set [4][5]. A folder with `SKILL.md` at its root loads as a plugin of one skill [4]. Superpowers installs this way and calls its updates "often automatic" [11].
3. *An installer that writes into the project.* BMad writes `_bmad/` and keeps customisations in `_bmad/custom/` so that they survive updates. Its page gives no uninstall [9]. Spec Kit writes `.specify/`, keeps an install manifest, tells users to back up before a forced upgrade, and lists stale and duplicate command files as known problems [12].

Claude Code shows a plugin's cost as always-on and on-invoke and highlights an always-on figure of 2,000 tokens or more [6]. Its guidance for a rules file is under 200 lines, since longer files "reduce adherence", and where two instructions contradict, "Claude may pick one arbitrarily" [8].

**(b) Others measure with and without, on many tasks, several times.** Claude Code's plugin evals run each case in a with-arm and a without-arm, three runs an arm by default, in isolated sessions [7]. Anthropic's skill guidance says to build evaluations before the documentation [3]. Its guidance on agent evals asks for several trials a task, a clean environment for each, grading the outcome and not the path, and balanced sets, since "one-sided evals create one-sided optimization" [27]. Preregistration separates what was planned from what was found afterwards, and a change made after seeing results is reported as exploratory [30].

## What the framework does differently

**(a)**

- It copies none of its own files into the project, so the update machinery of [9] and [12] has nothing to act on. The project's side is one folder outside version control and one line in the rules file, each on the owner's yes.
- It is started by name alone. With `disable-model-invocation: true` the description is "not in context" [1], so its always-on cost in Claude Code is nil.
- The whole repository is the skill's folder, and `SKILL.md` only routes. Role files are read whole, and again after each compaction, which is the opposite of loading on demand [2][3].
- A newer commit is taken up only after the owner saw what differs. Others update automatically or pin by tag [5][9][11].

**(b)**

- Its README commits to terms written before the runs, to a result that counts against it, and to printing either result. The pages I read of BMad and Superpowers and the SuperClaude review give no measured benefit [10][11][13].
- It names the owner's attention as a counted gain, where published measures are almost all pass rates and tokens.

## Where the framework may repeat a known fault

1. **Weight of rules.** By `tools/cost.py` at its default, a Director's start is about 12,600 tokens and its first start about 19,900. Context files added over 20 percent to cost without raising success in general [16], and focused skills beat larger bundles [17].
2. **Chains of references.** `SKILL.md` names a role file, which names `roles/holding-a-role.md`, designs and the role's own folder: deeper than one level [2][3]. Whether sessions obey the instruction to read whole is untested.
3. **Collision with the project's rules.** A rules file and a role file can contradict, and the harness gives neither priority [8]. `roles/director/setup.md` handles an older Director file, not a rules file that contradicts a role.
4. **Compaction.** Claude Code re-attaches an invoked skill's text after compaction [1]. The page says nothing of the kind for files read with a tool, and a role taken by hand has no such hook.
5. **One piece of work.** `tasks/role-file-measure.md` speaks of "the piece of work". MetaGPT's role ablation used seven of seventy tasks that its authors generated, with single values and no spread [22]. On SWE-Bench-Verified single runs differed by 2.2 to 6.0 points [28].
6. **Measures that reward the framework's habits.** "Questions that reach the owner" is zero for a session that never asks, and asking is what raised results on underspecified tasks [31]. Plugin evals exclude a check that "can never pass without the plugin" because it would "inflate Δ" [7].
7. **More tokens mistaken for better method.** Token use alone explained 80 percent of the variance in one evaluation [20], and single agents matched multi-agent systems once thinking tokens were held equal [23].
8. **The author's account.** In a randomised trial developers believed AI had sped them up by 20 percent and measured 19 percent slower [29]. The README's line on five projects is such an account, and says so.

## Ideas proposed

**(a)**

1. Say in the install step that the folder is named `arrf`. Source [2]. Changes: the skill is valid under the open format too.
2. Write `${CLAUDE_SKILL_DIR}` where `SKILL.md` says "this folder", with a plain sentence for other harnesses. Source [1]. Changes: the session is given the path.
3. Let the one line in the rules file also say that a holder reads its role file again after a compaction. Source [8]: the root rules file survives compaction. Changes: the re-read no longer rests on a summary.
4. Decide whether a plugin install is offered. The cache path "changes with every version" and old versions are removed after 14 days [5]. Changes: the sheet cannot hold a fixed path.
5. Separate what is shipped from `tasks/`, `reports/` and `research/`, by a release branch or a subfolder. Sources [4][9]. Changes: a user's session cannot wander into the framework's own work.
6. Take Apache 2.0 for the tools with CC-BY-4.0 for the texts, as the format's own repository does [15], or MIT for all, as BMad and Superpowers do [10][11]. Anthropic's example skills are Apache 2.0 [14].
7. Print the README's cost column as always-on, each start, and first start. Source [6].

**(b)**

8. Three pieces of work, not one, in a repository that the framework was not built on. Sources [22][27].
9. A third arm with a one-page rules file that states the same goal. Sources [16][23]. Changes: the framework is told apart from any written rules.
10. Leave out of the score what only the framework arm can produce, such as the report and the board. Source [7].
11. Count questions against a key written beforehand. Sources [27][31].
12. Pin the model and the harness version, and give each run a fresh clone that cannot see another run. Sources [7][27].
13. A second reader who sees only the final state and does not know the arm. Source [27].
14. Write down, before the terms are fixed, what trial runs had already shown. Source [30].
15. Pair the comparison by task and print the spread of each arm. Source [26].

**Terms for one small comparison, proposed.**

- *The work.* Three small tasks in one frozen repository, each with a goal in an owner's words, hidden checks written beforehand, and eight planted decisions: four that a key says are the owner's and four that the files answer. A scripted owner answers from a fixed sheet and is absent for a fixed part of each run.
- *The arms.* A: the harness and the project's rules file. B: the same, with the framework started by its skill. C: as A, with the one-page rules file. Same model, effort, tools and turn limit.
- *The runs.* Five a task an arm: 30 runs, 45 with C. It is called a pilot. By my own arithmetic (normal approximation, 5 percent, 80 percent power), telling 40 percent from 90 percent needs about 11 runs an arm, and 50 from 80 about 36.
- *Counted.* Hidden checks passed. Owner decisions asked and missed, and questions that the files answered. Claims of "done" that the checks refute. Faults that the blind reader finds. Tokens from the harness's own record, turns, time. Words the owner had to read.
- *Against the framework.* B's checks and faults are no better than A's by more than the spread among A's own runs. Or B misses more owner decisions than A. Or B is no better than C. Every run is printed, with the cost beside every gain [25].

## What was measured elsewhere

- Curated skills raised the pass rate from 33.9 to 50.5 percent over 87 tasks and 18 configurations, by deterministic verifiers [17].
- Repository context files, on SWE-bench tasks and on issues from repositories with such files: no general gain, cost up over 20 percent [16].
- Multi-agent coordination, 260 configurations on six benchmarks: from minus 70.0 percent on sequential planning to plus 80.8 on decomposable work. Without central verification errors propagate more [18].
- Seven multi-agent frameworks, over 1,600 annotated traces: 14 failure modes, and gains "often minimal" [19].
- A lead agent with subagents beat a single agent by 90.2 percent on an internal research eval, at about 15 times the tokens of a chat, from about 20 queries with a rubric judge and human testers [20].
- MetaGPT's roles: executability 1.0 with one agent and 4.0 with four, at $0.915 against $1.385 [22].
- 162 personas on 2,410 factual questions: no gain over no persona [21].
- Method: standard errors, differences paired by question, and the number of questions computed beforehand [26]. Accuracy reported without cost is named as a fault of agent benchmarks [25].

## Not found, and not sure

- No published with-and-without comparison of a role framework over days of work with an absent owner. The measured sources use benchmark tasks.
- No measure of an owner's reading load or of questions across a long run. [31] is the nearest.
- No study of onboarding a new user by an agent, no survey of licences, and no filed complaint about an installer overwriting a user's files. [12] documents that risk from the maker's side.
- Sources [16] to [19], [21], [23], [25], [28] and [31] were read as abstract pages only. Pages reached me through a fetch tool that answers from the page, so a figure is as good as that reading.
- Search results named further papers that I did not open. They are not used here.
- From memory, not read: nothing in this note rests on memory alone.

## Anything else

- The usage line in `tools/cost.py` shows `--chars-per-token 4.0`, and the code's default is 2.3. The two give a Director's start of about 7,200 and 12,600 tokens. Newer Claude models produce about 30 percent more tokens for the same text [32], so the table must name the model it was held against.
- The README as I read it says the skill "is not built" and counts "two small tools". A draft `SKILL.md` and three tools stand.
- `disable-model-invocation` is Claude Code's own field and not in the open format's table [1][2]. It also stops preloading into subagents [1], so a session that the Director starts needs the folder's path in its brief.
- A root folder named `references/` reads, to someone who knows the format, as the skill's on-demand documentation [2]. I did not open it.
- Plugin evals default to 10 turns and 300 seconds a run [7]. That fits a working role's one task and not a Director's day.
- The persona result [21] says nothing against a role as a procedure. It speaks against expecting quality from the "Meet the Reviewer!" framing.
- Subagents without shared context make conflicting unspoken decisions [24]. The board and the sheet answer this, and the comparison above does not test them.

## Sources

All opened on 2026-12-25.

1. Claude Code documentation, skills. https://code.claude.com/docs/en/skills . Backs: skill locations, `disable-model-invocation` ("Description not in context, full skill loads when invoked"; not preloaded into subagents), `${CLAUDE_SKILL_DIR}`, re-attachment after compaction (the first 5,000 tokens a skill, 25,000 together), plugin-root `SKILL.md`. The last 9,715 characters of the page were not read.
2. Agent Skills specification. https://agentskills.io/specification . Backs: `name` "must match the parent directory name", under 5,000 tokens and 500 lines, references one level deep, the frontmatter table, the `references/` convention.
3. Skill authoring best practices, Claude platform documentation. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices . Backs: partial reads of nested references, "Build evaluations first", the baseline without the skill, three scenarios.
4. Plugin manifest reference, Claude Code documentation. https://code.claude.com/docs/en/plugins-reference . Backs: the `version` field pins, a root `SKILL.md` loads as a single skill, `${CLAUDE_PLUGIN_ROOT}`.
5. Plugin loading reference, Claude Code documentation. https://code.claude.com/docs/en/plugins/loading.md . Backs: the cache path by version, the version from the commit, plugins loaded in place and copied, removal of old versions after 14 days, auto-update.
6. Measure plugin cost and usage, Claude Code documentation. https://code.claude.com/docs/en/plugins/measure.md . Backs: always-on and on-invoke cost, the highlight at 2,000 tokens.
7. Test plugins with evals, Claude Code documentation. https://code.claude.com/docs/en/plugin-evals.md . Backs: with-arm and without-arm, three runs by default (1 to 50), isolation, graders excluded because they "can never pass without the plugin", 10 turns and 300 seconds, pinning models.
8. How Claude remembers your project, Claude Code documentation. https://code.claude.com/docs/en/memory . Backs: under 200 lines, "reduce adherence", "may pick one arbitrarily", the root rules file survives compaction.
9. BMad Method, install page. https://docs.bmad-method.org/start/install-bmad/ . Backs: `_bmad/`, `_bmad/custom/`, updates, pinning by tag, no uninstall described.
10. BMad Method repository. https://github.com/bmad-code-org/BMAD-METHOD . Backs: MIT, install commands, no measured benefit on the page.
11. Superpowers repository. https://github.com/obra/superpowers . Backs: MIT, plugin install per harness, updates "often automatic", no measured results on the page.
12. Spec Kit upgrade guide. https://github.github.com/spec-kit/upgrade.html . Backs: files placed in the project, manifest and hash comparison, `--force`, backup warnings, stale and duplicate commands.
13. S. Gonsalvez, review of SuperClaude, DEV Community. https://dev.to/stevengonsalvez/superclaude-the-claudemd-framework-that-went-viral-1ced . Backs: the context cost of its instructions, unverified claims, 20 agents with personas. The author discloses a competing setup.
14. Anthropic skills repository. https://github.com/anthropics/skills . Backs: "Many skills in this repo are open source (Apache 2.0)", install by marketplace.
15. Agent Skills repository README. https://cdn.jsdelivr.net/gh/agentskills/agentskills@main/README.md . Backs: Apache 2.0 for code, CC-BY-4.0 for documentation.
16. Gloaguen et al., "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?", arXiv 2602.11988, v3. https://arxiv.org/abs/2602.11988 . Abstract page read.
17. Li et al., "SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks", arXiv 2602.12670, v4. https://arxiv.org/abs/2602.12670 . Abstract page read.
18. Kim et al., "Towards a Science of Scaling Agent Systems", arXiv 2512.08296, v3. https://arxiv.org/abs/2512.08296 . Abstract page read.
19. Cemri et al., "Why Do Multi-Agent LLM Systems Fail?", arXiv 2503.13657, v3. https://arxiv.org/abs/2503.13657 . Abstract page read.
20. Anthropic, "How we built our multi-agent research system". https://www.anthropic.com/engineering/multi-agent-research-system . Backs: 4 times and 15 times the tokens, 90.2 percent, 80 percent of variance, about 20 queries, a poor fit where agents share context.
21. Zheng et al., "When 'A Helpful Assistant' Is Not Really Helpful: Personas in System Prompts Do Not Improve Performances of Large Language Models", arXiv 2311.10054, v3. https://arxiv.org/abs/2311.10054 . Abstract page read.
22. Hong et al., "MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework", arXiv 2308.00352, v7, full text to character 100,000. https://arxiv.org/html/2308.00352v7 . Backs: 70 self-generated tasks, seven used, the table of the role ablation, no spread reported.
23. Tran and Kiela, "Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets", arXiv 2604.02460, v2. https://arxiv.org/abs/2604.02460 . Abstract page read.
24. W. Yan, "Don't Build Multi-Agents", Cognition, 2025-06-12. https://cognition.com/blog/dont-build-multi-agents . Backs: share context, actions carry implicit decisions.
25. Kapoor et al., "AI Agents That Matter", arXiv 2407.01502. https://arxiv.org/abs/2407.01502 . Abstract page read.
26. Anthropic, "A statistical approach to model evaluations". https://www.anthropic.com/research/statistical-approach-to-model-evals . Backs: standard errors, clustering, paired differences, power analysis.
27. Anthropic, "Demystifying evals for AI agents". https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents . Backs: trials, a clean environment, outcome over path, balanced sets, 20 to 50 tasks, reading transcripts.
28. Bjarnason, Silva and Monperrus, "On Randomness in Agentic Evals", arXiv 2602.07150, v3. https://arxiv.org/abs/2602.07150 . Abstract page read.
29. METR, "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity". https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ . Backs: 16 developers, 246 issues randomised, 19 percent slower, believed 20 percent faster. The page carries a notice that newer data exist.
30. Center for Open Science, preregistration. https://www.cos.io/initiatives/prereg . Backs: planned against unplanned, what a registration holds, transparent changes, deviations reported as exploratory.
31. Vijayvargiya et al., "Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering", arXiv 2502.13069, v3. https://arxiv.org/abs/2502.13069 . Abstract page read.
32. Token counting, Claude platform documentation. https://platform.claude.com/docs/en/build-with-claude/token-counting . Backs: the count is an estimate, newer models produce "approximately 30 percent more tokens".

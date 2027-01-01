---
title: The task system, held against what is written elsewhere
status: first pass by an agent that holds no role, 2026-12-25; not checked by a second reader
changes: frozen
---

# The task system, held against what is written elsewhere

## What others do

**Files in the repository.** Backlog.md keeps one markdown file a task, with a status, acceptance criteria, and definition-of-done points that every task inherits from the project's settings. It refuses to close a task with unticked points unless forced, and shows drafts and an agent's questions in one queue [10]. Spec Kit and Kiro derive a plan and a task list from a specification [11][12]. OpenAI's ExecPlan is one self-contained file a piece of work, with required parts for progress, surprises and a decision log [8]. Anthropic's harness for long runs keeps a feature list in JSON whose `passes` field is the only thing a session may change. Each session starts by reading it and by running one end-to-end test [1].

**Behind a tool.** Beads keeps issues in a versioned database beside the code: dependencies, a query for ready work, a claim in one atomic step, and ids that do not collide across branches. It tells agents not to track work in markdown lists [9]. Claude Code's agent teams keep a shared list outside the repository, with three states, dependencies, claims behind a file lock, assignment or self-claim, and hooks that can refuse a completion [5]. The list survives compaction [6].

**Bare.** The C compiler project used one lock file a task, with the push to a shared remote as arbiter [3]. Cursor went from locks to planners who make tasks and workers who carry them out [7].

**Outside the field.** Scrum holds one Definition of Done for all work, apart from the criteria of one item [19]. Kanban limits started work and tracks its age [20]. Issue trackers call the claim that nobody works on "cookie-licking" and clear it by hand [22].

## What the framework does differently

1. It splits a task over two homes: text and end in version control; holder, order and wait in one live file outside it. Backlog.md stays in files and reads every branch and worktree for the newest state [10]. Beads and Claude Code leave the branch altogether [5][9]. I found the split nowhere else.
2. State is read from file, folder and row. Every other system stores a status.
3. The writer says that a task is done, after reading evidence beside each point. The nearest is the contract between a builder and an evaluator [2]. No task tool I read asks for evidence a point.
4. The task holds no history, only five replaced lines. ExecPlan demands the opposite [8].
5. A task is given, and a session picks only when told to. Cursor arrived there after flat self-coordination, where agents "avoided difficult tasks" [7].
6. Small work has no file, and the writer's text has a cap. This answers the main complaint against specification-first tools, where a small bug became 4 user stories with 16 acceptance criteria [13].
7. A wait is free text. Elsewhere it is a link that a tool follows to list ready work [5][9][10].
8. Every rule is kept by prose and the Director's reading. Others put a mechanism behind the rules that matter most: a field that alone may change [1], a forced flag [10], a hook or a lock [5].

## Where the framework may repeat a known fault

1. **Rules in prose that are not kept.** Anthropic chose JSON because a model is less likely to alter it than markdown [1]. Böckeler "frequently saw the agent ultimately not follow all the instructions" [13]. Teammates in Claude Code sometimes fail to mark tasks complete [5]. The rule that "Done when" changes only on the writer's word has no check behind it, though version control makes one cheap.
2. **The claim.** Replacing a line and reading it back is safe only where the write fails if the line changed since it was read. The first writer's reading back does not see a second writer who comes after it. Cursor found that locks were held too long or never released, and that writes which fail on a changed state held up better [7]. The design names the gesture and not the property.
3. **A soft check at the end.** Agents grade their own work high, and an evaluator "talked itself into" approving [2]. Verifiers checked only that code compiles [15]. Here a checker apart from holder and writer is asked only for risky work.
4. **The reader who does not come.** Of 600 rejected pull requests by agents, 38% were never reviewed [18]. Cursor removed its integrator because it "created more bottlenecks than it solved" [7]. Here every end waits on its writer, or on the Director in the writer's place.
5. **Old claims and hidden work.** The Director checks that a holder lives, not how long it has held [22]. A waiting task does not count against the limit of one, so blocked work can pile up; Kanban counts it as started [20].
6. **Dead ends walked twice.** Step repetition was the most frequent failure in the largest study, at 15.7% [15]. The compiler agents kept "a running doc of failed approaches" [3]. "Where it stands" has no line for what failed, and a failed try is often never committed.
7. **Gaps the holder must notice.** Models "almost never" asked unprompted, and told a thinned task from a full one with an accuracy of 0.48 to 0.89 [17]. The fresh reading before the opening is the stronger guard, and it is skipped where the writer decides the work.

## Ideas proposed

1. A check at the close that lists every change to "Why", "Done when" and "Limits" since the take that has no dated line [1][10]. Changes: a small tool; the writer's step at the end.
2. A roster write must fail where the row changed since it was read [5][7]. Changes: one sentence in both files.
3. One standing list of end conditions for every task, on the sheet [10][19]. Changes: one line in the template.
4. A new holder checks one ticked point again before building on it [1]. Changes: "Taking", step 2.
5. One line in "Where it stands" for what was tried and did not work [3][8][15]. Changes: the template; the cap of five lines.
6. A wait on a task is written as that task's file name, so that a script lists the free rows [5][9]. Changes: the rule for "Waits on".
7. The day of the take stands in the row, and the Director reads its age [20][22]. Changes: "Holder"; "Keeping the list", step 1.
8. One point in each task uses the result as its user would [1][16]. Changes: the guidance on "Done when".
9. Before starting, the holder says how each point will be checked, and the writer agrees [2]. Changes: "Taking", for risky tasks.

## What was measured elsewhere

- **Failures of systems of agents** [15]: 1,642 traces from 7 systems, labelled against 14 kinds of failure by a model checked against human annotators (kappa 0.77). No or incomplete verification 8.2%, wrong verification 9.1%. A verification step added to one system raised success by 15.6 points.
- **Tests against a maintainer's judgment** [16]: 4 maintainers read 296 test-passing patches by models, blind. They would merge 68% of the human patches; set against that, their merge rate lay about 24 points under the grader's.
- **Asking** [17]: 500 issues thinned by a model, with a simulated user who held the full text. Made to ask, the best model won back 89% of its full-text result.
- **Pull requests by agents** [18]: 33,596, of which 71% merged. Of 600 rejected ones read by hand, 23% were duplicates.
- **Cost of an evaluator** [2]: alone, 20 minutes and $9; with planner and evaluator, 6 hours and $200. Single runs, judged by the author.
- **A checklist at the end** [23]: 8 hospitals, before and after; deaths 1.5% to 0.8%. The commentary calls the design weak.

## Not found, and not sure

- I found no measurement of agents with a task system against agents without one, none of a draft or review state, and none of Beads, Backlog.md, Spec Kit or Kiro. Böckeler measured nothing [13]. One paper passes on "up to 50%" fewer errors from two trade articles that I did not open [14].
- Every page was read through a tool that answers questions about a page. Its quotes were not checked a second time.
- Not opened: the first post on Beads (refused) and Backlog.md's page on take-over across branches (not found).
- From memory, not read: a closed issue in the common trackers can be edited and reopened, which is less than the design's first table says of it.

## Anything else

- `tasks/size-pass.md` writes its wait under "Where it stands". The design says that state is written nowhere but in file, folder and row.
- `tasks/package-draft.md` has 657 words from "Why" to the end of "Limits". One point has 225 words and three dated changes inside it. Such a point is a part with a file of its own.
- Several points in both tasks are judgments ("makes a reader want to try the framework") and none of the three kinds of check that the design names. Either a fourth kind is named, a named reader's judgment, or the examples are held to the three.
- One harness dropped its context resets and its sprints when a newer model came [2]. A rule of the task system may age the same way.
- Compaction can lose "subtle but critical context" [4]. I did not read whether a session reads its task again after one.
- A gate before the start is warned against where it holds for all work [21]. The fourth rule of the opening already keeps it light.
- Nothing I read shows that the design rests on a mistake.

## Sources

1. Anthropic, "Effective harnesses for long-running agents". https://anthropic.com/engineering/effective-harnesses-for-long-running-agents . Backs: the JSON feature list, the `passes` field, the session's start, features marked done untested.
2. Anthropic, "Harness design for long-running application development". https://anthropic.com/engineering/harness-design-long-running-apps . Backs: the contract before a sprint, self-grading, the lenient evaluator, cost and duration, what a newer model made unneeded.
3. Anthropic, "Building a C compiler with a team of parallel Claudes". https://anthropic.com/engineering/building-c-compiler . Backs: lock files, the push as arbiter, tests as verifier, the document of failed approaches.
4. Anthropic, "Effective context engineering for AI agents". https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents . Backs: compaction and what it can lose.
5. Claude Code documentation, "Orchestrate teams of Claude Code sessions". https://code.claude.com/docs/en/agent-teams.md . Backs: states, dependencies, the file lock, assignment and self-claim, hooks, the limitation "Task status can lag".
6. Claude Code documentation, "Interactive mode", section "Task list". https://code.claude.com/docs/en/interactive-mode.md . Backs: "Tasks persist across context compactions".
7. Cursor, "Scaling long-running autonomous coding". https://cursor.com/blog/scaling-agents . Backs: locks, writes that fail on change, risk-averse agents, planners and workers, the integrator removed.
8. OpenAI Cookbook, "Using PLANS.md for multi-hour problem solving". https://developers.openai.com/cookbook/articles/codex_exec_plans.md . Backs: the required parts of an ExecPlan and its wording of acceptance.
9. Beads, README. https://github.com/steveyegge/beads . Backs: the database, ready work, the atomic claim, hash ids, the advice against markdown lists.
10. Backlog.md, README. https://github.com/MrLesk/Backlog.md . Backs: the task file, inherited definition-of-done points, the forced close, the review queue, reading across branches, the folder for finished tasks.
11. GitHub Spec Kit, quickstart. https://github.github.com/spec-kit/quickstart.html . Backs: the phases from specification to tasks.
12. Kiro documentation, "Specs". https://kiro.dev/docs/specs/ . Backs: the three files and the task list derived from them.
13. Birgitta Böckeler, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl", 2025-10-15. https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html . Backs: 4 stories and 16 criteria for a small bug, instructions not followed, nothing measured.
14. Deepak Babu Piskala, "Spec-Driven Development", arXiv 2602.00180. https://arxiv.org/html/2602.00180v1 . Backs: no experiment of its own; the "up to 50%" claim at second hand.
15. Cemri, Pan and others, "Why Do Multi-Agent LLM Systems Fail?", arXiv 2503.13657v3. https://arxiv.org/html/2503.13657v3 . Backs: traces, kappa, the share of each failure, the 15.6 points. The first 100,000 characters were read.
16. METR, "Many SWE-bench-Passing PRs Would Not Be Merged into Main", 2026-03-10. https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/ . Backs: 296 patches, 4 maintainers, 68%, the gap of about 24 points.
17. Vijayvargiya and others, "Ambig-SWE", arXiv 2502.13069v3. https://arxiv.org/html/2502.13069v3 . Backs: the settings, "almost never", the detection accuracies, 89%.
18. "Where Do AI Coding Agents Fail? An Empirical Study of Failed Agentic Pull Requests in GitHub", arXiv 2601.15195. https://arxiv.org/html/2601.15195 . Backs: 33,596 pull requests, 71.48% merged, the reasons among 600 rejected.
19. The Scrum Guide. https://scrumguides.org/scrum-guide.html . Backs: the Definition of Done.
20. The Kanban Guide. https://kanbanguides.org/english/ . Backs: control of started work, work item age.
21. Mike Cohn, "The Dangers of a Definition of Ready". https://mountaingoatsoftware.com/blog/the-dangers-of-a-definition-of-ready . Backs: a gate before the start that becomes a stage gate; guidelines over rules.
22. MediaWiki, "Bug management/Assignee cleanup". https://www.mediawiki.org/wiki/Bug_management/Assignee_cleanup . Backs: "cookie-licking", the clean-up about twice a year of claims two years old.
23. Canadian Journal of Surgery, commentary on Haynes and others 2009. https://pmc.ncbi.nlm.nih.gov/articles/PMC2810011 . Backs: the design, the figures and the criticism of the checklist study. The study itself was not opened.

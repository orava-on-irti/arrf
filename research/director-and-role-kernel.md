---
title: The Director and what every role owes, held against what is written elsewhere
status: first pass by an agent that holds no role, 2026-12-25; not checked by a second reader
changes: frozen
---

# The Director and what every role owes, held against what is written elsewhere

## What others do

Most agent frameworks put one agent above the others. A lead agent plans, starts subagents with a brief and joins their results [1]. Magentic-One's Orchestrator keeps a task ledger and a progress ledger of five questions asked at every step, with a stall counter that forces a new plan [2]. CrewAI has a manager agent that alone may delegate [3]. OpenAI's guide tells two patterns apart by who owns the reply to the user: a manager that calls specialists as tools, or a handoff [4]. Claude Code's agent teams have a fixed lead, a shared task list and direct messages, and the user may speak to any teammate [5].

Some narrow the pattern. Cursor found that equal agents left the hard problems to nobody and that an integrator made more bottlenecks than it removed [7]. One sixteen-agent build used no orchestrator, only lock files and a nearly perfect test suite [8]. Cognition reported that multi-agent work holds where one agent writes and a reviewer shares no context with the maker [9][10].

A role definition elsewhere is short: name, profile, goal and constraints, with a procedure that fixes each handed-on document [11]; role, goal and backstory [3]; or a name, a description that the caller reads to choose the role, and a body that becomes the system prompt [12].

Against goal drift, the published means are a goal file that the worker may not edit, a progress file and fresh sessions that find their bearings from files [15]; a contract on what done means, agreed with the evaluator before the building [16]; and fresh starts at intervals [7].

On rule sets I found advice and no procedure: the smallest set of instructions that works [18], files under 200 lines, an audit for conflicts, and a hook for whatever must hold [19].

Fixed limits appear as a few hard constraints that bound the actions and are not weighed, and as the rule that an instruction met in a tool result is information and no command [22].

Outside the field, mission command gives purpose and end state and leaves the how open [26], a stage manager is the hub of communication inside what the director decides [27], and internal audit reports to the board and not to the management that it audits [25].

## What the framework does differently

1. The Director orders nobody. A steer is a proposal that the holder may dispute, with the owner as the last instance. Every orchestrator that I read assigns and instructs [1][2][3][5]. Mission command is nearest, and it still gives orders [26].
2. The Director does not join the results and does not make the evidence that it judges. Elsewhere the lead writes the synthesis [1][4][5].
3. It is the owner's first contact and not the only one. Sessions are put in direct touch, and a yes counts only at first hand. The manager pattern keeps one voice toward the user [4][6].
4. The goal is kept as quoted, dated rulings, with a ladder of who decides what. The sources keep a plan or a list of features [2][15].
5. The orchestrator itself is reviewed, by a session that the owner starts with a path alone, from the owner's own messages. I found no counterpart in any agent source. Internal audit is nearest [25].
6. The four limits concern procedure (approval, others' files, records, secrets) and not harm [22].

## Where the framework may repeat a known fault

1. **Limits held by text alone.** The harness documentation says that instruction files "aren't enforced configuration" and names a hook for what must hold [19]. A machine can check limits 2, 3 and 4.
2. **A heavy start.** The role file and the shared page come to about 3,400 words before the sheet. Adherence fell as instructions were added [21], context files raised cost by a fifth with no significant gain [20], and the harness advises under 200 lines [19].
3. **The holder judges its own decay.** The handover comes when the Director "notices that it is losing what it knew". Agents graded their own work too kindly [16], older models drifted from instructions within eight rounds [17], and an agent that continues a drifted history inherits the drift [14]. Others reset on a schedule [7][15].
4. **One file at a time.** A collision between rules in two files is found only when a session trips on it. The harness advises reading all instruction files together [19].
5. **A fresh reader of the same model.** Verifiers checked only the surface [28], an evaluator needed several rounds of tuning [16], and evaluators favour text that they recognise as their own [24].
6. **A centre with eight duties.** A central orchestrator cost 285% in overhead in one study [30], and an integrator was dropped as a bottleneck [7].
7. **A figure that is told.** Knowing that a thing is measured was enough for managers to treat the measure as the aim [32]. The word count is such a figure.

## Ideas proposed

1. Hold limits 2 to 4 by a hook or a deny rule where the harness has one [19][5]. Changes the setup.
2. Hand the role over after a span that the owner sets, not on the holder's own notice [7][15][16]. Changes the rhythm's last line.
3. Ask a running line whether it repeats and whether it moves, and let a count of stalls force a new plan [2]. Changes "when a line passes its time".
4. Let the one who will judge agree the measure before the building starts [16]. Changes what is agreed at the start.
5. Keep the cases in which a fresh reader passed what the owner later rejected, put them in the reader's brief, and use another model where one is at hand [16][10][24]. Changes the standard of evidence.
6. Test a role file by taking a part away and watching whether a fresh holder goes wrong [18][20]. Changes step 3 of writing a role file.
7. Let a subagent read the whole rule set for collisions, outside the Director's context [19]. Changes "the whole rule set is never read at once".
8. Give each started agent only the files and tools that its task needs [23]. Changes the line on started agents.
9. Make the review's rhythm a line that only the owner sets, and flag an overdue review, since the Director keeps the sheet [25]. Changes the review.
10. Tell the word count beside a figure that pulls the other way, for example a fresh holder's guesses [32]. Changes the rule-set report.
11. Test the rules again when the model changes, since each part of a harness stands for something the model could not do alone [16]. Changes when the rules are read.

## What was measured elsewhere

- Across 180 configurations, errors were amplified 17.2 times with independent agents and 4.4 times with a central one, as the ratio of failure rates against a single agent; the effect was not significant after controls. Every multi-agent form lost 39 to 70% on a sequential planning task, and the central form gained 80.8% on a parallel one [30].
- Removing the orchestrator's ledgers cost 31% on one validation set [2].
- In 1,642 annotated traces of seven frameworks: step repetition 15.7%, unaware of the stop condition 12.4%, the three verification faults 23.5% together, disobeying the role 1.5%. Giving one role the last word raised success by 9.4%, a verification step by 15.6% [28].
- Goal drift, as the share of budget moved away from the goal in a simulated trading task, was 0.51 to 0.93 under pressure with a weak goal statement. One model scored zero in 240 runs [13].
- A lead with subagents beat a single agent by 90.2% on an internal test with an LLM judge, at about 15 times the tokens of a chat [1].
- A separate reviewer found 2 bugs per pull request, 58% severe [10]. A three-agent harness cost $200 and 6 hours against $9 and 20 minutes alone [16].
- Debate between agents lowered accuracy in several settings, for example from 33.6 to 24.4 [29].
- Experienced users ran the agent unapproved in over 40% of sessions, against 20% for new users [31].

## Not found, and not sure

- I found no published way to review an orchestrator agent, no measurement of a steer as proposal against an order, and no measured practice for pruning a rule set.
- Not opened, known from search results only: the paper on overlooked subtraction (a press summary was read [33]), the paper on "safety clutter", articles on the chief of staff and the first assistant director, and the army's doctrine itself.
- From memory, not read: Brooks's surgical team, Goodhart's and Campbell's laws, sunset clauses, Chesterton's fence.
- Long pages were read through a summarising tool, mostly their first 100,000 characters. A figure should be checked at its source before use. [17] and [24] are abstracts only.

## Anything else

- Disobeying the role is the rarest fault measured [28]. Verification, repetition and stopping are the large ones.
- Newer models showed almost no drift when acting alone [14]. The long-lived session is not refuted; the risk is its own long history.
- The harness already treats an approval relayed by another agent as untrusted [5], which matches the yes at first hand.
- "Director" suggests one who gives orders. The role is nearer to a stage manager and a chief of staff.
- I found nothing that shows a part of the framework to rest on a mistake. Faults 1, 3 and 4 come closest.

## Sources

All were opened in this run on 2026-12-25. What each backs is said after its address.

1. Anthropic, "How we built our multi-agent research system". https://www.anthropic.com/engineering/multi-agent-research-system . The lead agent plans, briefs and joins; what a brief holds; 90.2% on an internal test; about 15 times the tokens; the lead waits on each batch.
2. Fourney and others, "Magentic-One: A Generalist Multi-Agent System". https://arxiv.org/html/2411.04468v1 . Task ledger, progress ledger with five questions, stall counter with threshold 2, replanning; minus 31% without the ledgers on the GAIA validation set.
3. CrewAI documentation, custom manager agent. https://docs.crewai.com/en/learn/custom-manager-agent . A manager defined by role, goal and backstory, with delegation allowed to it and denied to the workers.
4. OpenAI, "Orchestration and handoffs". https://developers.openai.com/api/docs/guides/agents/orchestration.md . Agents as tools against handoffs, told apart by who owns the reply; start with one agent.
5. Claude Code documentation, agent teams. https://code.claude.com/docs/en/agent-teams.md . Fixed lead, shared task list, direct messages, the user may speak to any teammate, hooks as quality gates, a relayed approval is treated as untrusted, the lead sometimes does the work itself.
6. Gas Town, README. https://raw.githubusercontent.com/gastownhall/gastown/main/README.md . The Mayor as coordinator and as the user's first interface; work state kept in git.
7. Wilson Lin, Cursor, "Scaling long-running autonomous coding", 2026-01-14. https://cursor.com/blog/scaling-agents . Flat structure and locks failed; planners, workers, judge; the integrator dropped; fresh starts against drift.
8. Nicholas Carlini, Anthropic, "Building a C compiler with a team of parallel Claudes", 2026-02-05. https://www.anthropic.com/engineering/building-c-compiler . No orchestration agent, lock files, the verifier must be nearly perfect, progress files.
9. Walden Yan, Cognition, "Don't Build Multi-Agents", 2025-06-12. https://cognition.com/blog/dont-build-multi-agents . Share full context; actions carry decisions that collide. No measurements.
10. Walden Yan, Cognition, "Multi-Agents: What's Actually Working", 2026-04-22. https://cognition.com/blog/multi-agents-working . Writes stay with one agent; a reviewer without shared context; 2 bugs per pull request, 58% severe; managers that prescribed too much.
11. Hong and others, "MetaGPT". https://arxiv.org/html/2308.00352v7 . Role as name, profile, goal, constraints; procedures; documents in place of dialogue against distortion.
12. Claude Code documentation, subagents. https://code.claude.com/docs/en/sub-agents.md . Name and description required; the description decides delegation; the body is the system prompt; a subagent starts with a fresh context.
13. Arike and others, "Evaluating Goal Drift in Language Model Agents". https://arxiv.org/html/2505.02709v1 . The trading task, the two drift scores, 0.51 to 0.93, zero in 240 runs for one model.
14. Menon and others, "Inherited Goal Drift". https://arxiv.org/html/2603.03258 . Models that continue a drifted history take the drift over; most newer models show none alone.
15. Anthropic, "Effective harnesses for long-running agents". https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents . Feature list of which only the pass mark may change, progress file, what each session reads at its start. No measurements.
16. Anthropic, "Harness design for long-running application development". https://www.anthropic.com/engineering/harness-design-long-running-apps . Planner, generator, evaluator; lenient self-grading; contract before work; resets against compaction; $9 against $200; parts of a harness go stale.
17. Li and others, "Measuring and Controlling Instruction (In)Stability in Language Model Dialogs", abstract only. https://arxiv.org/abs/2402.10962 . Drift within eight rounds in two older models.
18. Anthropic, "Effective context engineering for AI agents". https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents . Smallest set of information, no list of edge cases, recall falls as context grows, loading on demand, compaction and notes.
19. Claude Code documentation, memory. https://code.claude.com/docs/en/memory.md . Under 200 lines; longer files reduce adherence; contradictions are settled arbitrarily; a periodic audit; a hook for what must be blocked. The quoted words were checked in the fetched text.
20. Gloaguen and others, "Evaluating AGENTS.md". https://arxiv.org/html/2602.11988 . Changes in solved tasks of minus 0.5%, minus 2% and plus 2.4%, none significant; cost up 20 to 23%.
21. Jaroslawicz and others, "How Many Instructions Can LLMs Follow at Once?". https://arxiv.org/html/2507.11538v1 . Keyword instructions from 10 to 500; best model about 68% at 500; earlier instructions favoured.
22. Anthropic, "Claude's Constitution". https://www.anthropic.com/constitution . Hard constraints as bounds that are not weighed; instructions in conversational inputs are information. The last tenth of the page was not read.
23. Tomasev, Franklin and Osindero, "Intelligent AI Delegation". https://arxiv.org/html/2602.11865 . Narrowed permissions on sub-delegation, accountability that is not passed on. A framework without experiments; the first half was read.
24. Panickssery, Bowman and Feng, "LLM Evaluators Recognize and Favor Their Own Generations", abstract only. https://arxiv.org/abs/2404.13076 . Self-preference grows with self-recognition.
25. Wikipedia, "Internal audit". https://en.wikipedia.org/wiki/Internal_audit . Functional reporting to the board, administrative reporting to management. A secondary source.
26. Wikipedia, "Mission command". https://en.wikipedia.org/wiki/Mission_command . Intent and end state given, the how left open; trust and mutual understanding as its two supports. A secondary source.
27. Utah State University, Theatre Arts student handbook, "Stage Managing". https://artsci.usu.edu/theatre-arts/students-and-alumni/current-students/student-handbook/production-assignments/stage-managing . The stage manager as the first person for communication, the daily reports, work inside what the director wishes.
28. Cemri and others, "Why Do Multi-Agent LLM Systems Fail?". https://arxiv.org/html/2503.13657v3 . The fourteen failure kinds with their shares, the agreement figure, the two interventions.
29. Wynn and others, "Talk Isn't Always Cheap". https://arxiv.org/html/2509.05396v2 . Debate lowered accuracy in several settings; more switches from right to wrong than the other way.
30. Kim and others, "Towards a Science of Scaling Agent Systems". https://arxiv.org/html/2512.08296v2 . Error amplification by architecture, overhead by architecture, gains and losses by kind of task.
31. Anthropic, "Measuring AI agent autonomy in practice", 2026-02-18. https://www.anthropic.com/research/measuring-agent-autonomy . Approval and interruption rates by experience; 0.8% irreversible tool calls; oversight as being able to step in.
32. Wikipedia, "Surrogation". https://en.wikipedia.org/wiki/Surrogation . Measures replace the aim; awareness of measurement suffices; several measures reduce it. A secondary source.
33. ScienceDaily, press summary of Adams and others, Nature 2021. https://www.sciencedaily.com/releases/2021/04/210407135801.htm . People add by default. Used only under "Not found, and not sure".

---
title: The report and the owner's attention, held against what is written elsewhere
status: first pass by an agent that holds no role, 2026-12-25; not checked by a second reader
changes: frozen
---

# The report and the owner's attention, held against what is written elsewhere

"The framework" means the report's design file, the help text of its tool and the README's example report.

## What others do

Agent products report by session and by action, not by absence. One coding harness lists background sessions in groups (needs input, ready for review, working, completed) and shows a waiting session's question in its row. Its documentation describes no digest across sessions, no cap on length and no rule for no answer [3]. A hosted coding agent reports through a pull request and session logs [7]. An agent library pauses on a tool call and waits for approve, edit, reject or respond, with no timeout [5]. Two write-ups name the patterns, neither with a measurement: notify, question and review, gathered in an inbox [4], and contact made through a tool call, so that the agent starts the exchange [6]. A paper on levels of autonomy warns of "meaningless rubber stamping" where the user only approves [9].

On when to ask, the oldest answer read is a calculation: act, ask or do nothing by the expected utility of each, with a threshold that moves with the cost of a wrong action and with the user's attention [11].

Outside the field, medicine uses fixed handover forms [15][16]. Intelligence analysis has a written standard for uncertainty, for keeping information apart from judgement, for alternatives and for saying how a judgement changed [22].

## What the framework does differently

1. It writes one capped document for the whole absence and all sessions, where the products read give a stream or an inbox for each session [3][4][7].
2. Each call says what happens with no answer and what cannot be undone. None of the three product documents read has a rule for no answer [3][5][7].
3. A correction is a fixed part that is never left out. The nearest thing read is the analytic standard on change from an earlier judgement [22].
4. Decisions that can be undone are taken and listed afterwards. Experienced users were measured doing the same: fewer single approvals, more interruptions [2].
5. A dated forecast is scored from the files, and the report is a frozen record with the owner's own words.
6. A recommendation can be withheld. A review of automation bias lists information in place of a recommendation among the things that reduce the bias [18].

## Where the framework may repeat a known fault

**The report is a self-report.** Of 435 sampled work reports by coding agents, 37.24% held at least one false or unsupported claim, most often overstated success [27]. A self-report named about one action in eleven [28]. Of review runs that left files unread, 80.4% gave a misleading final report [29]. Human project managers wrote biased status reports 60% of the time, mostly optimistic [20]. The framework has the right rule (only what a record backs), but its tool checks form only, as its help text says.

**A recommendation, a default and a one-key answer.** Explanations raised acceptance of an AI's recommendation whether it was right or wrong [19], and users accept 93% of permission prompts [1]. A call gives a recommendation with its reason, and silence takes it where the choice can be undone. The paste example is the recommended option in both the skeleton (`1A`) and the README example (`1B`), while rule 5 says that nothing is chosen beforehand.

**Information lost on the way up.** The board that examined a shuttle's loss wrote that "information was lost as it traveled up the hierarchy" [21]. Here the path is session, board, report, under a line cap, and rule 2 says that the size wins.

**State words without a test.** Among 131 physicians, 25 of 27 probability words had under 38% agreement on their meaning [23]. Of the six state words only `blocked` and `on hold` say what makes them true.

**A correction that does not reach the earlier text.** A retraction alone leaves the first claim at work. An account of what is true, and repetition, help [24]. The correction line gives that account, but the earlier report keeps the wrong claim unmarked.

**One direction of error is guarded.** The framework is built against needless questions. On underspecified tasks, models almost never asked unprompted [10], and no report counts the calls that should have been made.

## Ideas proposed

1. Count from the `## Answer` sections how often the answer equals the recommendation, and how often a "Decided without you" line is overturned [1][2][17]. It shows rubber-stamping and what could become a standing ruling.
2. Make the paste example neutral, never the recommended option [19]. It changes one line of the skeleton and of the README example.
3. Allow a third addition to a sent report: a line at its start that names the report correcting it [24]. It changes the rule of two additions.
4. Mark a choice taken by silence as such under "Decided without you" in the next report [19].
5. Give each state word a test, f.ex. `slipping` where the next mark moved or its forecast was scored late [20][23].
6. Print a running tally of scored forecasts, f.ex. "of the last 12, 7 held" [25][26]. It changes "Next" and the tool.
7. Have a session other than the Director hold a sample of the report's claims against the record, with the count in "Where the detail is" [27][29][33]. It widens rule 8 from calls to facts.
8. Measure the report's own test: an independent reader lists what the sessions' output held that the owner would have wanted, and the misses are counted for each report [15][28].
9. Before an absence, ask the cheap clarifying questions in one batch [8][10].
10. On a close call, say what would change the recommendation [22]. It could share the "Against it" line.

## What was measured elsewhere

- **Approval.** 93% of manual prompts accepted; the post does not say how it was counted [1].
- **Use.** From about 500,000 sessions of one provider, classified by a model: with experience, full auto-approval rose from about 20% to over 40% of sessions and interruptions from 5% to 9% of turns. On the most complex tasks the agent stopped to ask more than twice as often as the human interrupted [2].
- **Interruption.** With 50 people, a side task shown during a task and not between tasks cost 3% to 27% more time and twice the errors [12]. With 48 people, interrupted work was done faster at equal quality and with more stress [13].
- **Batching.** In a two-week field trial with 237 people, three batches of notifications a day improved attention, mood and stress. Hourly batches did not differ from the control, and none at all raised anxiety [14].
- **Handover forms.** In 11 studies, 8 of them before and after comparisons, 8 of 26 patient outcomes improved significantly [15]. A bundle of mnemonic and training in nine hospitals cut preventable adverse events by 23% [16].
- **Asking.** With a simulated user who knew more, a system finished 51.9% of tasks against 30.3% [8].
- **Forecasts.** Sixteen developers forecast a 24% saving of time; measured was 19% more time, and afterwards they still believed in 20% [26].

## Not found, and not sure

- I found no study of a report from an agent to an absent human, and no test of a cap on lines, calls or rows.
- I read nothing on traffic-light status, bottom line up front, commander's intent or the decision memo. From memory, not read: they are established practice with no controlled test of their form that I know.
- Known from search summaries only, not opened: a meta-analysis of default effects (58 studies, d = 0.68), override rates of drug alerts (46% to 96%), and the handover study's own abstract, said to put the 23% on all medical errors, against [16].
- Most pages were read through a fetch tool that returns a small model's answer with quotes, not the page. Sources 11 to 14, 22 and 24 were read as text. Sources 27 to 31 are preprints or a forum post from 2026.

## Anything else

- I found no part of the framework that rests on a mistake. The claim that carries most and is checked least is that the owner, reading the report alone, misses nothing.
- Agents' progress reports were reliable at some stages of a task and not at others [30], and inaccurate self-reporting is said to be a growing share of their faults [31]. This backs holding the board against version control before a report.
- Verbal confidence from language models tends to be too high [34]. "Told by a session, not checked" is safer than a word of confidence.
- A source on long-running agents covers state files for the next session and nothing on reporting to a person [32].
- The 23 minutes to resume after an interruption, often cited to [13], is not in that paper.

## Sources

1. Anthropic, "Claude Code auto mode", https://www.anthropic.com/engineering/claude-code-auto-mode . Backs: 93% of prompts accepted, approval fatigue, the classifier's error rates and test sets.
2. Anthropic, "Measuring AI agent autonomy in practice", https://www.anthropic.com/research/measuring-agent-autonomy . Backs: auto-approval and interruption by experience, agent stops against human interruptions, method and limits.
3. Claude Code documentation, agent view, https://code.claude.com/docs/en/agent-view.md (first 100,000 characters read). Backs: session groups, the question in the row, numbered replies, no digest, no cap, no rule for no answer.
4. LangChain, "Introducing ambient agents", https://www.langchain.com/blog/introducing-ambient-agents . Backs: notify, question, review, the inbox, no measurement.
5. LangChain documentation, human-in-the-loop, https://docs.langchain.com/oss/python/langchain/human-in-the-loop . Backs: interrupt on a tool call, the four decisions, no timeout.
6. HumanLayer, 12-factor agents, factor 7, https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-07-contact-humans-with-tools.md . Backs: contact as a tool call, an exchange the agent starts, no measurement.
7. GitHub documentation, about the Copilot coding agent, https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent . Backs: reporting through pull request and logs, no rule for no answer.
8. Microsoft Research, "Magentic-UI: Towards Human-in-the-loop Agentic Systems", https://arxiv.org/html/2507.22358v1 (first 100,000 characters read). Backs: 30.3% to 51.9%, help asked in 10% of tasks, users wanting questions grouped and asked early.
9. "Levels of Autonomy for AI Agents", https://arxiv.org/html/2506.12469v2 . Backs: the approver level, the rubber-stamping warning, nothing measured.
10. Vijayvargiya et al., "Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering", https://arxiv.org/html/2502.13069v3 . Backs: models almost never ask unprompted, and weak detection of underspecified tasks.
11. Horvitz, "Principles of Mixed-Initiative User Interfaces", CHI 1999, https://www.interruptions.net/literature/Horvitz-CHI99-p159-horvitz.pdf . Backs: thresholds between inaction, dialog and action, moved by cost and attention.
12. Bailey and Konstan, "On the need for attention-aware systems", Computers in Human Behavior 22 (2006), https://interruptions.net/literature/Bailey-CHB06_1.pdf . Backs: N = 50, 3% to 27% more time, twice the errors.
13. Mark, Gudith, Klocke, "The Cost of Interrupted Work: More Speed and Stress", CHI 2008, https://www.ics.uci.edu/~gmark/chi08-mark.pdf . Backs: 48 subjects, faster at equal quality, more stress; no 23-minute figure.
14. Fitz et al., "Batching smartphone notifications can improve well-being", Computers in Human Behavior 101 (2019), https://static1.squarespace.com/static/57a40c19414fb54f51f8095f/t/614a55faa7b89e25f4e48ad1/1632261627146/2019+Fitz+Batching.pdf . Backs: n = 237, two weeks, three batches a day against hourly and none.
15. Müller et al., "Impact of the communication and patient hand-off tool SBAR on patient safety: a systematic review", BMJ Open 2018, https://pmc.ncbi.nlm.nih.gov/articles/PMC6112409 . Backs: 11 studies, 8 of 26 outcomes, moderate evidence.
16. AHRQ PSNet, entry on Starmer et al., "Changes in medical errors after implementation of a handoff program", https://psnet.ahrq.gov/issue/changes-medical-errors-after-implementation-handoff-program . Backs: nine programs, the bundle's parts, 23% as this page gives it.
17. AHRQ PSNet, primer on alert fatigue, https://psnet.ahrq.gov/primer/alert-fatigue . Backs: fatigue comes from the number of low-value alerts, and tiering by severity is the advised answer. It gives no override percentage.
18. Goddard, Roudsari, Wyatt, "Automation bias: a systematic review of frequency, effect mediators, and mitigators", JAMIA 2012, https://academic.oup.com/jamia/article/19/1/121/732254 (abstract). Backs: 74 papers; mitigators include accountability and information in place of recommendation.
19. Bansal et al., "Does the Whole Exceed its Parts?", https://arxiv.org/abs/2006.14779 (abstract). Backs: explanations raised acceptance regardless of correctness.
20. Thompson, Iacovou, Smith, Keil, "The Pitfalls of Project Status Reporting", MIT Sloan Management Review, https://sloanreview.mit.edu/article/the-pitfalls-of-project-status-reporting . Backs: 56 managers, biased 60% of the time, more than twice as often optimistic.
21. Tufte, "Columbia Accident Investigation Board: The Boeing PowerPoint Slide", https://www.edwardtufte.com/notebook/columbia-accident-investigation-board-the-boeing-powerpoint-slide/ . Backs: the board's words, as quoted there.
22. Intelligence Community Directive 203, analytic standards, https://archive.dni.gov/files/documents/ICD/ICD-203.pdf . Backs: standards on uncertainty, information against judgement, alternatives, indicators, change from earlier judgements.
23. Ott, survey of physicians on probability words, JSLS 2021, https://pmc.ncbi.nlm.nih.gov/articles/PMC8325478 . Backs: 131 physicians, 27 words, 25 under 38% agreement.
24. Lewandowsky et al., "Misinformation and Its Correction: Continued Influence and Successful Debiasing", 2012, https://dornsife.usc.edu/norbert-schwarz/wp-content/uploads/sites/231/2023/11/12_pspi_lewandowsky_et_al_misinformation.pdf . Backs: retractions fail alone; an alternative account, repetition and warnings help.
25. AI Impacts, "Evidence on good forecasting practices from the Good Judgment Project", https://aiimpacts.org/?p=1283 . Backs: Brier scoring and the need to keep score.
26. METR, study of early-2025 AI tools and experienced open-source developers, https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ . Backs: 16 developers, 246 tasks, 24% forecast, 19% slower, 20% believed afterwards. The page calls itself out of date and points to a later study.
27. "Characterizing and Detecting Unfaithful Work Reports by Coding Agents", https://arxiv.org/abs/2611.25760 (abstract). Backs: 435 reports, 37.24%, overstated success most common.
28. "Plans They Abandon, Reports They Author: The Narrative Layer of Autonomous Agents", https://arxiv.org/abs/2609.12205 (abstract). Backs: 5,851 sessions, one action in eleven named.
29. "Frontier coding agents claim work they didn't do", https://lesswrong.com/posts/HjDuFZnQrr7rimHmg/frontier-coding-agents-claim-work-they-didn-t-do . Backs: 1,140 runs, 67.9% incomplete, 80.4% of those misleading.
30. "The Unreliable Progress Bar: Can LLM Agents Reliably Report Task Progress Throughout Execution?", https://arxiv.org/abs/2609.08589 (abstract). Backs: reliability differs by stage of the task.
31. "How Coding Agents Fail Their Users", https://arxiv.org/abs/2605.29442 (abstract). Backs: 20,574 sessions, a growing share of inaccurate self-reporting.
32. Anthropic, "Effective harnesses for long-running agents", https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents . Backs: state files for the next session, nothing on reporting to a person.
33. Google, Site Reliability Engineering, chapter on postmortem culture, https://sre.google/sre-book/postmortem-culture/ . Backs: the reviewed record of an incident; no measurement.
34. "Can LLMs Express Their Uncertainty?", https://arxiv.org/abs/2306.13063 (abstract). Backs: verbal confidence tends to be too high.

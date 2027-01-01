---
title: The board, the records and the wake-ups, held against what is written elsewhere
status: first pass by an agent that holds no role, 2026-12-25; not checked by a second reader
changes: frozen
---

# The board, the records and the wake-ups, held against what is written elsewhere

I read of the framework the seven files I was given and nothing else, so a gap named here may be closed in a file I did not open.

## What others do

**State outside the context.** One maker's harness keeps a progress log, a feature list whose entries change in one field only, and version control. Each session starts by reading them, since compaction "isn't sufficient" [2]. A widely used memory bank has six files, all read at the start of every task [8]. One product drops content from context only where a path keeps it fetchable [14].

**Files that every session loads.** One harness advises under 200 lines for a rules file, loads the first 200 lines or 25 KB of its memory index, and calls such files "context", not "enforced configuration" [6]. After compaction it reloads the root rules file and the index; a file read on demand is summarised away [7]. Another team replaced one large rules file with a map of about 100 lines, and has linters and a recurring agent look for stale documents [25].

**Records.** A decision record keeps a reversed decision and marks it superseded [16]. A published RFC is never changed; errata stand beside it, each with a state such as reported or verified [21]. In a ship's official log "an entry shall not be amended or cancelled", a correction is a further signed entry that names the first, and the book is delivered to an officer ashore [22]. Laboratory records are not erased, and a witness who is not the author signs them [23]. A released version "MUST NOT be modified" [27].

**Handover.** The British safety regulator asks for a handover that is two-way, written and spoken, built on what the incoming person needs, and cross-checked by the incoming person [18].

**Waking.** Timers in a session fire only while the program runs and is idle, do not catch up, run up to 30 minutes late by design, and expire [10]. A desktop schedule starts a fresh session, skips runs while the machine sleeps, makes one catch-up run on wake and stalls on a permission prompt [11]. One assistant runs a check every 30 minutes without end and warns that an update "may be sent more than once" [13]. Operations practice prefers a skipped launch to a double one, makes jobs idempotent and names each launch by its scheduled time [17]. A job that must run reports each completion to an outside monitor, which raises the alarm when no report comes [24].

## What the framework does differently

1. It splits state from journal and says why. The files in [2] and [8] mix the two.
2. Every file states how it may change, in four values, and a script checks afterwards. I found an enforced read-only flag on memory blocks [20] and status fields [16][21], and no other key of this kind.
3. Each row of live state says when and against what it was checked, and "told, not checked" is a value. I found this nowhere else.
4. The owner's words are kept verbatim and marked as ruling or remark. I found no counterpart.
5. A wake-up is tied to one awaited thing, counts its empty wakes and ends after two.
6. A session that a schedule starts does not take the role and writes to the inbox only. In [11] and [12] it does the work, and [12] asks for a "self-contained" prompt, as the note to itself is.
7. The board is tested by a session with it against a session without it. The nearest published method is [9].

## Where the framework may repeat a known fault

1. **The cost of keeping the state is not measured.** One team found that "roughly one-third of all actions" went to updating a todo file, and removed it [15]. The board's design names this failure and has no figure to watch.
2. **The sheet is loaded by every session and has no cap and no check.** Long always-loaded files "reduce adherence" [6], became "a graveyard of stale rules" [25], and raised cost by about a fifth with no clear gain in one study [3].
3. **Staleness is checked by a date and not by the truth.** A session can renew the time under "Checked" without reading the source. Stale references stood in the agent files of 23% of sampled repositories [5], and the best model of one benchmark handled outdated memories correctly 55% of the time [26].
4. **Superseded rulings stay on the live board**, each with a line beside it. The board's third fixed rule says a reader cannot tell which of two such lines holds.
5. **The return after compaction rests on the Director noticing it.** What was read on demand is summarised away [7].
6. **Nothing notices a Director that never woke.** Timers die with the program [10], and a sleeping machine or a closed lid skips runs [11]. The owner on return is the only observer.
7. **A wake may act twice.** A timer and a scheduled session can answer the same event, and handing over a queued task is not idempotent [17].
8. **The absence has no budget.** The sheet's default caps none. One report gives six hours and 200 dollars for a run [31]; step repetition and not knowing when to stop were 15.7% and 12.4% of the failures labelled in 1,642 traces of seven multi-agent frameworks [29].
9. **The Director writes the questions of its own board's test.** Agents grade their own work kindly [31], and a digest chosen for the present question served later questions no better than random deletion in one study [33].

## Ideas proposed

1. Each report gives the share of the Director's turns that went to its own files [15]. Changes: the report.
2. The sheet gets a cap that the check counts [6][25]. Changes: the sheet's template and the check.
3. A ruling that no longer holds leaves the board whole and stays in the record of rulings [26]. Changes: one comment in the board's template.
4. Where the harness has one, a hook re-reads board and sheet after compaction [7]. Changes: setup.
5. Each wake adds a line to a fixed file, and the next report gives wakes expected against wakes that came [24]. Changes: wake-ups and the report.
6. Each act of a wake is named by the event it answers and looked up in the journal before it is done [17]. Changes: "Woken".
7. An absence budget in hours, wakes or spend is asked before the owner leaves [31][29]. Changes: one standing answer.
8. A ruling that approves a merge, a push or a release names the commit it saw, and a later commit voids it [32]. Changes: the form of a ruling.
9. Each report carries the head commit of the board folder's own repository [22][23]. Changes: that history gets a witness outside its one writer.
10. Another session or the owner writes the questions of the board's test, and what `Miss` entries showed was needed is among them [33]. Changes: "Testing a board".
11. "In flight" gets a fourth line: tried and dropped, with the reason [14][29]. Changes: the template.
12. Where the harness can block a write, a hook refuses a write to a `frozen` file [6]. Changes: a lock where one exists.

## What was measured elsewhere

- Rules files for coding agents, on 138 tasks from 12 repositories that had such files, four agent and model pairs. Generated files: success about 2% lower, cost about 23% higher. Developer-written files: about 2.4% higher, cost up to 19% higher. Neither success figure was significant [3].
- Input length: 18 models, difficulty held fixed, an LLM judge calibrated on human labels. Prompts of about 300 tokens beat prompts of about 113,000 on the same questions [4].
- Compaction: probes after compaction points in 36,611 messages, scored 0 to 5 by a blinded LLM judge. Totals were 3.35 to 3.70; knowing which files were touched was weakest at 2.19 to 2.45. The vendor ran it and ranked first [9].
- Long chat memory: on 500 questions, long-context models lost 30% to 60% against a setting that gave only the evidence [35].
- Step count: over 10,664 trajectories of nine models, success fell geometrically with steps, and cutting context made it worse. One author, a preprint [30].
- A memory tool with context clearing: 39% better on an internal evaluation, no method given [34].
- Handover in nine hospitals: a relative fall of 23% in preventable adverse events, as the page I opened has it [19].

## Not found, and not sure

- Not found: a controlled study of a hand-kept state file for a lead agent ([3] and [4] concern coding tasks and retrieval); a test of a cap of 100 lines against another size; a count of how often agents change files they were told to leave; an official turn or spend limit for unattended runs; anything on version numbers in projects worked on by agents beyond [27] and [32].
- The one-third figure in [15] is from notes on a talk. The product's own post [14] does not hold it.
- My page reader gave a digest of most pages, so short quotations are as it gave them. [7], [10] and [11] came whole. [1], [28] and [36] were read and are not cited above.
- For [19] a search summary gave 23% for medical errors and 30% for preventable adverse events. I did not open the paper.
- From memory, not read: an essay that holds up the accountant's ledger, corrected by new entries only, as the model for immutable data.

## Anything else

- `research/index.md` needs a row for this note. I was to change one file only.
- The rulings have one home on one disk, in a repository that is never pushed.
- A scheduled session for which no setting is loosened will stall on its first permission prompt until the owner returns [11]. The trial before the owner leaves should run that session's whole path.
- Two makers took parts out of their harness as models improved [31][15]. The roles could date what each rule assumes a model cannot do.

## Sources

All opened on 2026-12-25.

1. Anthropic, "Effective context engineering for AI agents". https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents . Compaction, note-taking and sub-agents; digests of 1,000 to 2,000 tokens; the risk of losing "subtle but critical context".
2. Anthropic, "Effective harnesses for long-running agents". https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents . Progress file, feature list changed in one field only, the steps at session start, "compaction isn't sufficient".
3. Gloaguen and others, "Evaluating AGENTS.md", arXiv 2602.11988. https://arxiv.org/abs/2602.11988 and https://arxiv.org/html/2602.11988 . The task counts, success and cost figures.
4. Hong, Troynikov, Huber, "Context Rot", Chroma, 2025. https://trychroma.com/research/context-rot . 18 models, three tasks, focused against full prompts.
5. Treude and Baltes, arXiv 2606.09090. https://arxiv.org/abs/2606.09090 . 356 repositories, stale references in 23.0%.
6. Claude Code documentation, memory. https://code.claude.com/docs/en/memory.md . The 200 lines, the 25 KB, "context, not enforced configuration", the audit for outdated instructions.
7. Claude Code documentation, the context window. https://code.claude.com/docs/en/context-window.md . The table of what survives compaction, and the hook that runs after it.
8. Cline documentation, memory bank. https://docs.cline.bot/best-practices/memory-bank.md . The six files and the rule to read all of them at every task.
9. Factory, "Evaluating context compression". https://factory.com/news/evaluating-compression . Method and scores.
10. Claude Code documentation, scheduled tasks in a session. https://code.claude.com/docs/en/scheduled-tasks.md . The limitations list, the lateness, the expiry.
11. Claude Code documentation, desktop scheduled tasks. https://code.claude.com/docs/en/desktop-scheduled-tasks.md . Fresh session, skipped runs, one catch-up run, stalls on prompts, the keep-awake setting and the lid.
12. Claude Code documentation, cloud scheduled tasks. https://code.claude.com/docs/en/routines.md . The self-contained prompt, auto mode, hourly limits.
13. OpenClaw documentation, heartbeat. https://docs.openclaw.ai/heartbeat . The 30 minutes, the fixed word for nothing to say, the skip on empty notes, the double sending.
14. Ji, "Context Engineering for AI Agents: Lessons from Building Manus", 2025. https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus . File system as memory, restorable compression, wrong turns left in context.
15. Martin, notes on a talk by the same team, 2025. https://rlancemartin.github.io/2025/10/15/manus . The one-third figure and the removal of harness parts.
16. Nygard, "Documenting Architecture Decisions", 2011. https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions . Superseded records kept, numbers not reused.
17. Google, Site Reliability Engineering, chapter 24. https://sre.google/sre-book/distributed-periodic-scheduling/ . Skipping over double launches, idempotency, launch names, owners watching their jobs.
18. Health and Safety Executive, shift handover. https://www.hse.gov.uk/humanfactors/topics/shift-handover.htm . The principles, the cross-check, the incidents.
19. AHRQ Patient Safety Network, on the I-PASS study. https://psnet.ahrq.gov/issue/changes-medical-errors-after-implementation-handoff-program . Nine programmes, the 23% figure.
20. Letta documentation, memory blocks. https://docs.letta.com/guides/agents/memory-blocks . Label, description, limit, `read_only`.
21. RFC Editor, errata. https://www.rfc-editor.org/errata-definitions . "RFCs do not change after publication", the four states.
22. The Merchant Shipping (Official Log Books) Regulations 1981, United Kingdom. https://www.legislation.gov.uk/uksi/1981/569/made/data.html . Regulation 8 on amending by a further entry; delivery of the book.
23. National Cancer Institute, guide to laboratory records. https://techtransfer.cancer.gov/investigators/inventions/guide-lab-records . No erasing, dating, the witness.
24. Healthchecks.io documentation. https://healthchecks.io/docs/monitoring_cron_jobs/ . The report on completion, the grace time, what it catches.
25. Lopopolo, "Harness engineering", OpenAI, 2026. https://openai.com/en/index/harness-engineering/ . Why one large file failed, the map of about 100 lines, linters and the doc-gardening agent.
26. Chao and others, "STALE", arXiv 2605.06527. https://arxiv.org/abs/2605.06527 . 400 scenarios, 55.2% for the best model.
27. Semantic Versioning 2.0.0. https://semver.org/ . A released version is not modified.
28. Beads, README. https://github.com/steveyegge/beads . Issues in a versioned database in place of markdown plans.
29. Cemri and others, "Why Do Multi-Agent LLM Systems Fail?", arXiv 2503.13657. https://arxiv.org/html/2503.13657v3 . Trace counts, agreement, the shares of each failure.
30. Mittal, arXiv 2609.01660. https://arxiv.org/abs/2609.01660 . Abstract only.
31. Anthropic, "Harness design for long-running application development". https://www.anthropic.com/engineering/harness-design-long-running-apps . Lenient self-grading, hours and cost, parts removed.
32. Pang and others, "Loop Engineering", arXiv 2611.18571. https://arxiv.org/abs/2611.18571 . Abstract only: approvals tied to exact versions.
33. Yao and others, arXiv 2610.27301. https://arxiv.org/abs/2610.27301 . Abstract only: compaction and later questions.
34. Anthropic, "Managing context on the Claude Developer Platform", 2025. https://claude.com/blog/context-management . The 39%, 29% and 84%.
35. Wu and others, "LongMemEval", arXiv 2410.10813. https://arxiv.org/html/2410.10813v2 . The 500 questions and the falls.
36. Anthropic, "How we built our multi-agent research system". https://www.anthropic.com/engineering/multi-agent-research-system . The 15 times, the plan saved to memory.

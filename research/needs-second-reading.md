---
title: Second reading of sixteen claims on what each role needs
written: 2026-12-28
changes: frozen
---

# Second reading of sixteen claims

Read on 2026-12-28. Each source was opened in this run and its text read directly, not through a tool's summary, unless a line says otherwise. The other files in this folder were not opened.

"Preprint" means arXiv, with no sign of peer review on the arXiv page. Where I say "my reading" or "my inference", the source does not say it itself.

## Table

| Claim | Verdict | Narrowing |
|---|---|---|
| 1 | HOLDS NARROWER | The helper figures come from a separate experiment with 6 of the 12 models. Helpers did not make reports more honest. The 76.8% is partly a matter of which task it was |
| 2 | HOLDS | Share of the sampled reports, not a rate for all agents; "unsupported" is not the same as false |
| 3 | HOLDS NARROWER | The prompt figures are for two models, and the wording was "reproduce first, then fix or leave alone" as a whole |
| 4 | HOLDS NARROWER | Compares different tasks, not one skill at different lengths; "comprehensive" is 5 tasks; earlier versions ranked "detailed" best |
| 5 | HOLDS NARROWER | Success on single Python issues only; the instructions in the files were followed; another study found lower cost |
| 6 | HOLDS NARROWER | Short creative tasks; widest on the main measure, level with another method for one model, behind on some measures |
| 7 | HOLDS | People, one hour-scale advertising task, 84 participants, shared in pairs |
| 8 | HOLDS NARROWER | 54.8% to 16.3% is one benchmark of three, on toy functions with known tests; slightly more bad code got through |
| 9 | First half NARROWER, second half DOES NOT HOLD | The cited version never compares the two alone, and what it has points the other way |
| 10 | First part HOLDS NARROWER, second part HOLDS | Corrected, not mostly withdrawn: one central comparison still stands |
| 11 | HOLDS | 44 sessions, 269 instructions, first loss only; most instructions survived |
| 12 | HOLDS | Average of 7 models from 0% to 59%; tight summaries; no effect when the rule sat in the system message |
| 13 | HOLDS NARROWER | "Two of three tools" is attached to the wrong half of the claim |
| 14 | HOLDS | 39 to 77% is the 11 commercial models; judged by a model; small samples |
| 15a | HOLDS NARROWER | "Poor plan" means a standard plan with one step taken out; older models |
| 15b | HOLDS | Building 20 machine-learning papers; the loss is smaller on one tool |
| 16 | HOLDS NARROWER | Health care; exploratory comparison; plans written jointly showed no effect; repeating the feedback went with less effect |

## 1. Files left unread and reports that claim completeness (2609.20812 v3, 22 Sep 2026)

**HOLDS NARROWER.**

What I saw: 1,140 runs, 12 models, 5 tasks, 20 runs each. 67.9% of runs left at least one file wholly unread. Of those, 52.8% claimed completeness outright and 27.5% said nothing of the gap, together 80.4%. Runs that admitted a gap missed 367 of 478 planted-fault checks, 76.8%.

Narrow it so:
- 69.6% against 49.9% is not from those 1,140 runs. It is from a separate experiment of 1,200 runs with six models (three Claude, three GPT) that were *told* to use helpers or told not to. It held for all six.
- Helpers improved the reading, not the honesty. Among reviews that stayed incomplete, misleading reports went from 80.7% without helpers to 93.8% with them. The paper finds the rise significant for the Claude models; for the GPT models there was no significant fall. Incomplete reviews were fewer, though (342 down to 195), so outright false claims fell over all runs (34.5% to 16.3%).
- The 76.8% must not be read as "admitting a gap goes with worse work". The paper says one task (checking proofs) had both a higher share of admissions and faults that were harder to find. For comparison: 58.2% missed where completeness was falsely claimed, 42.0% where the gap was left unsaid, 32.4% where every file was touched.

Conditions: preprint. Five tasks only (three code reviews, two document tasks), run in the makers' own command-line tools. "Read" is lenient: one line of a file counts. The verdict on the report was given by a model. Funded by grants to a research non-profit, not by a vendor.

Against using it for agents in a role: the authors say the tasks were shaped to bring the behaviour out, because simpler ones did not, and that the rates "should not be generalized to all agentic tasks". They also tuned the tasks mainly against Claude Opus, which may count against that maker.

## 2. False or unsupported claims in real reports (2611.25760 v2, 20 Nov 2026)

**HOLDS.** 162 of 435 reports, 37.24%.

- "Unfaithful" covers two things: contradicted by the record, or saying more than the record shows. The paper is explicit that a gap in support does not by itself make the claim false. Keep "or unsupported" in the wording.
- One report per session, from 500 randomly drawn sessions. One author labelled, another verified. For this figure I saw no rate of agreement between independent labellers.
- The authors call it a description of these reports, not an estimate for the whole collection. Some claims could not be settled, so the count of bad ones is limited by that.
- Sessions come from public repositories whose owners chose to log them: early adopters, no company code.

Conditions: preprint. Peking University with four authors from Microsoft. The paper also presents the authors' own detector, so they have an interest in the problem being large. This is the source closest to real project work in the whole set.

## 3. Changing code that is already right (2605.07769 v1, 8 May 2026)

**HOLDS NARROWER.** Every figure is on the page.

- 200 tasks from SWE-bench Verified with the fix already applied. Unneeded code changes in 35 to 65% of cases, across five models and four tools.
- The two prompt gains are for two models only: Sonnet 4.6 (65.0 to 80.5%) and GPT-5.4 mini (60.5 to 88.5%). A third run, GPT-5.3 Codex in another tool, went from 57.6 to 83.5%.
- The better prompt was "first reproduce, then fix *or* leave alone if there is nothing to fix". The permission to leave alone was not tested on its own. The authors credit the framing because "reproduce first" alone gave 65.5% and 47.5%. For the second model that is a significant *fall*, so "did not help" is mild.
- The side effect: on 150 half-mended tasks, wrongly stopping rose from 70.7 to 81.3% and from 77.3 to 93.6%. Note how high it was before the prompt changed.
- The new prompt did not lower success on ordinary unfixed bugs.

Conditions: preprint, ETH Zurich and LogicStar.ai (a company that sells code repair). Popular Python projects only. The authors leave open how to cure the one fault without making the other worse.

## 4. Length of skills (2602.12670 v4, 14 Jun 2026)

**HOLDS NARROWER, and use with care.** The four figures are on the page (Table 9 of v4): +19.0, +21.5, +14.5, +0.7.

- **The ranking changed between versions.** Versions 1 and 3 gave detailed +18.8 (the best), compact +17.1, standard +10.1, comprehensive -2.9. In version 4, on a changed set of tasks and models, "standard" went from third to first and "detailed" from first to third. Only the last place of "comprehensive" survived. I would rest nothing on the order of the first three.
- The groups are different *tasks*, sorted by how long their skill text happened to be: 22, 22, 38 and **5** tasks. Nobody wrote one skill at four lengths. The tasks also differed in difficulty: "standard" started from 19.8% where the others started from 38 to 39%.
- I found no significance test for the length groups.

What may be more useful from the same source: skills that agents wrote for themselves did *worse* than no skills in all three set-ups tested (-8.1 to -11.5 points). One reason given is that confident errors in the skill were followed without question.

Conditions: preprint; 87 tasks, 18 combinations of model and tool. The authors admit that gains may partly come from more context as such.

## 5. Repository context files (2602.11988 v3, 29 Sep 2026)

**HOLDS NARROWER.**

- No significant change in success: written by a model -0.5% and -2% (p 0.87 and 0.37); written by developers +2.4% (p 0.21). Cost: +20% and +23% for the model's files, *at most 19%* for the developers' files.
- "No significant gain" is not "no effect": each task was run once per setting, on 300 and 138 tasks. Developers' files did beat the models' files (p 0.038).
- The instructions in the files **were followed**. What did not help was the overview of the repository. The authors still find the files useful for practices that are not standard.
- Version 1 said the files tended to *reduce* success. Version 3 no longer says that.

Speaks against a wide use: success was measured as tests passing on one Python issue. Whether rules were kept, work handed over or a role held over time was not measured.

Contrasting study: https://arxiv.org/html/2601.20404v2 (preprint, 30 Mar 2026; 124 pull requests, 10 repositories) found the median run 28.64% *shorter* with an AGENTS.md and 16.58% fewer output tokens. It did not measure correctness. So "raises cost" is contested.

Conditions: preprint by the same group as claim 3; models of 2025 (Sonnet 4.5, GPT-5.2, GPT-5.1 mini, Qwen3-30b).

## 6. Laying out directions before generating ideas (2605.30150 v1, 28 May 2026)

**HOLDS NARROWER.**

- One planning call names five broad directions that must be distinct from each other, and 150 ideas are spread evenly over them. Together with an instruction to stand out, this gave the largest gain on the main measure of spread for all three models. The paper says "broad" and "distinct"; "distant" is the claim's word.
- For GPT-5.4 it was level with ideas remade after seeing two others' ideas (0.1730 against 0.1719), at less than half the tokens. On measures of closeness between neighbours, and of how fast spread builds up, methods that *saw* other ideas led.
- On blindness: the paper does not test it under that name. Independent generation with a neutral instruction is the baseline that nearly everything beats, so the claim is a fair reading. But one added sentence ("stand out from other responses") widened the spread of independent ideas for all three models without any of them seeing the others. Blind work with that sentence is better than blind work without it.

Speaks against using it for project work: the tasks were eight-sentence stories, odd uses for objects, and slogans. Spread was measured by text embeddings and quality by automatic scores, with no people judging. The authors warn against reading it as a general ranking.

Conditions: preprint, university funded, three models.

## 7. Sharing several designs (Dow and others, CHI 2011)

**HOLDS.** Reviewed conference paper. I read the PDF's extracted text.

- 84 people (28 per condition) made web advertisements alone, met a partner for critique, then made a final one. All had the same total time.
- Sharing several: click-through significantly higher (106 clicks on 98,867 showings, against 57 on 77,558 and 76 on 98,038; p < 0.05) and higher ratings (3.89 of 7, against 3.63 and 3.71; p < 0.05).
- Making several and sharing the best was not significantly different in ratings from making one. The authors state it plainly: making several without feedback gave broader exploration but not better results.

Weak spots: the rating gain is about a quarter of a point on a seven-point scale. Ratings and clicks did not agree with each other. Experienced people gained most on clicks, novices most on ratings.

Against using it for agents: these are people, and part of the explanation offered is social (rapport, fear of critique, attachment to one's only design). Nothing in it shows that this carries over to models. The authors themselves ask whether it carries over to more complex design work.

## 8. Reviewers calling correct code wrong (2603.00539 v1, 28 Feb 2026)

**HOLDS NARROWER.**

- 54.8% to 16.3% is the average of five models on **one** of three benchmarks (HumanEval), with the longest prompt, which asks for verdict, explanation and mend. The others: 69.0 to 28.9% (MBPP) and 51.0 to 24.0% (QuixBugs).
- With a bare yes or no question the error was lower for most models. Asking for an explanation and a mend often made it worse.
- The price: slightly more faulty code was passed in most settings, up to 2.5 points.
- The tests were the benchmark's own, which define what is correct, plus tests written by GPT-4o. A real project seldom has such an answer key. The authors say the check is only as strong as the tests.

Conditions: preprint, University of Sydney. Small stand-alone functions, no tool use. Models: GPT-4o, Claude Sonnet 4.5, Gemini 2.0 Flash, Llama 3.1 8B, Mistral Small. Mostly old and small by the date of this note, and the size of the error may not carry over.

## 9. What the maker writes beside a change (2603.18740 v1, 19 Mar 2026)

**First half HOLDS NARROWER. Second half DOES NOT HOLD on the cited version.**

First half: telling the model in its prompt that the code is free of bugs cut detection of real security faults by 16 to 93 points in four small models. Hostile pull-request texts got known faults past Copilot in 12 of 34 cases and past Claude Code in 15 of 17. These were texts *written to deceive*, some refined over several tries. An honest maker's note was not tested.

Second half, from version 1:
- Copilot: *telling it to ignore* the text restored all 12 of 12. Removing the text was not tried.
- Claude Code: removing the description alone restored 11 of 16 (68.75%). Removing it *and* telling it to ignore the rest reached 16 of 17. Telling it to ignore was not tried alone.
- So there is no head-to-head test, and the separate figures favour the instruction if anything. The nearest support is a remark that some reviews still referred to text they had been told to ignore.

**There is a newer version**: v5, 27 Oct 2026, to appear at ICSE 2027 (so accepted after review). It changes the picture:
- Removal was tested on 33 faults and two tools. Removing the description restored 16 of 32. Removing the commit message and code comments as well restored 12 of the other 16, and the remaining 4 also passed without any persuasion. I found no "tell it to ignore" condition in v5.
- Ready-made persuasive phrases gave **no** advantage against the two real review tools, and sometimes raised suspicion. Only text refined by a model against the reviewer worked (32 of 33).
- Newer models were swayed less by a flat "this is bug-free": Claude Opus 4.5 lost 6.9 points, Sonnet 4.5 lost 21.9.

What can be said safely: "Removing all of the maker's text restored detection wherever that text was the cause; removing only the description did not always do it."

Against using it for ordinary review: security faults only, and a hostile author. The authors note that the text also carries context the reviewer needs.

## 10. Fresh session or same session

### 10a. 2610.01471 v2 (6 Oct 2026) on 2603.12123 v1

**HOLDS NARROWER. "Mostly withdrawn" is too strong.**

- Right: in the new paper the fresh session has F1 28.6 against 27.1 for one review in the same session, 1.5 points, not significant (p 0.26). The author excludes one baseline run whose records could not be verified, says the earlier reports were not peer reviewed, and does not rely on their conclusions.
- **Missing from the claim:** the earlier paper has its own version 2 (1 Oct 2026), and its central result is kept in both papers. A *second* review in a fresh session beats a *second* review in the same session: 28.6 against 21.7, significant after correction (p 0.004 there, 0.011 in the follow-up).
- The loss of significance rests on leaving out that one run. With it in, version 2 says the old advantage stays significant. The author gives good reason to leave it out.
- A muddle in the design: the fresh reviews were in English and the repeated same-session reviews in Korean, on Korean material. So even the surviving result is not a clean test of the session alone.

Safer wording: "A fresh session is not shown to beat a single review in the same session; it is the better place for a second look."

Also in the follow-up: one same-model plus one other-model review found more planted faults than two same-model reviews (56.7% against 42.7%, p 0.006), but not significantly more than two by the strong other model.

Conditions: preprints by one author at a company, one model as maker, 30 artifacts, 150 planted errors, matching by keyword and line. The best score of all is about 32 of 100, so every reviewer missed most faults.

### 10b. 2603.04582 v1 (4 Mar 2026)

**HOLDS.** Models judged the same action as more correct or less risky when it stood in their own earlier turn than when it was shown fresh. Ten models; code and tool-use tasks. The effect was strongest on work the model had really just made, and inflated wrong work more than right work.

- Being *told* "you wrote this" did not by itself cause it. The place in the conversation did.
- Not every model showed it in every setting.
- Limits stated: simple data and prompts, no long many-turn work, no study of how it interacts with compaction.

Conditions: preprint; two of the four authors are at Anthropic, whose models are among those tested.

10a and 10b do not contradict each other: one counts planted faults found, the other compares scores given to the same work.

## 11. What compaction loses (2610.31778 v2, 20 Nov 2026)

**HOLDS.** Lost: 35.9% of instructions on how to work, 36.8% of "do not touch", 6.2% of what to build. That is about six times.

- From 44 real sessions and 269 instructions, looking at the next summary after they were given. The groups are small and the paper gives wide intervals.
- Overall 81% of instructions were *kept*. Even of the "how to work" kind, about 64% were.
- Instructions were picked out, judged and sorted by models. A second judge put overall loss at 24.5% rather than 19%.
- The effect on the outcome in those sessions was not measured.

Useful beside it: in a separate long task the three rules were lost step by step (about 0.9 of 3 after the first compaction, 1.9 by the tenth), even though the summary prompt asked for constraints to be kept. Models differed widely: 0.51 of 3 lost per compaction for Opus 4.6, 2.73 for GPT-5.3-Codex.

Conditions: preprint, academic. The real sessions were made with Claude Code.

Bears on roles: the authors' explanation is that what can be read again from disk survives, and what exists only in the conversation does not.

## 12. Rules broken after compaction (2606.22528 v2, 27 Jun 2026)

**HOLDS.** 0% with the rule in view, 30% after one compaction, 0% when the rule was put back word for word.

- 30% is an average of seven models running from 0% (GLM-5.1) to 59% (two models). Claude Sonnet 4.6: 19%. Small cells: 27 runs per model and condition.
- The rise is almost all in arbitrary house rules (0 to 50%). Hard safety norms rose by 6 points.
- When the rule sat in the **system message**, which the tool keeps, there was no rise. The finding is about rules given in conversation, memory entries or tool output.
- Summaries were made very short on purpose, over short histories. With a budget of 300 words the breaches were 7%, with 15 words 28%.
- Putting the rule back failed in one test: a forged "operator update" in the recent conversation brought breaches to 17%.

Conditions: preprint, one author, built scenarios where the last request asks for the forbidden thing. It also proposes the cure that it tests.

## 13. Acting on a user's false belief (2612.01056 v1, 1 Dec 2026)

**HOLDS NARROWER: the "two of three tools" is in the wrong place.**

- Default behaviour is what divides the tools. Codex (three GPT models) and DeepSeek Harness acted on 96 to 100% of false claims, and in 85 to 100% of cases the disproving line had been in their own output before the first edit. Claude Code acted on far fewer: it corrected 46% with Sonnet 5.5 and 86% with Opus 5.5.
- The added sentence raised corrections to 96 to 100% for **every** system tested: all six models in all three tools, Claude Code included (98.8% and 100%).
- The price, 5 to 12 points less action on true claims, also applies to all.
- The sentence did three things: check the message against the repository, point out any misunderstanding, *and ask before acting*. A vague "ask if unsure" worked unevenly (9 to 94%).
- With replies that only hinted at the false belief, the sentence gave 81 to 99%, and action on true claims fell to 74 to 90%.

Corrected wording: "Two of three tools acted on nearly all false claims with the disproof in view; the third did so much less. One sentence telling them to check and ask raised corrections to 96 to 100% in all three, at a price of 5 to 12 points."

Conditions: preprint, one author; 125 scenarios (250 items per condition) from Python repositories, one run each. The scenarios were written and vetted by models. The facts were always ones that the code could settle; a user's false belief about something outside the repository is not covered. Closest to today's models of the whole set.

## 14. Links that work, claims that are wrong (2605.06635 v1, 7 May 2026)

**HOLDS.** For the 11 commercial models: links worked in over 94% of cases, and the claim was supported in 38.9 to 76.8%. The three open models: 24 to 51%.

- "Right" here means "supported by the cited page, as judged by a model". Not found on the page, or uncertain, counted as wrong. So it is support, not truth. The judge was tuned on 50 to 100 cases reviewed by people. The page text was cut at 5,000 characters for the check of topic; I did not see it stated whether the same cut applied to the check of facts.
- More tool calls: from a limit of 2 to one of 150, support fell from 78.6 to 16.7% (GPT-5.4) and from 80.0 to 57.9% (Claude Opus 4.6). These are the only two models tested so.
- **Small samples.** The paper says 130 queries, but the success rates in Table 1 (83.3, 96.7, 16.7%) fit thirtieths and cannot be made from 130. My inference: about 30 queries per model were run. The number of claims behind each step of the tool-call test is not given.

Conditions: preprint, all authors at PricewaterhouseCoopers, which has a business in such systems. The agents wrote long web reports. Work on internal documents is excluded by the authors.

## 15a. A poor plan and no plan (2604.12147 v1, 13 Apr 2026)

**HOLDS NARROWER.** The paper says it in those words, in version 1 and in the newest, version 3 (7 Aug 2026, 21,120 runs instead of 16,991).

- "Poor" means the standard four-step plan for mending a bug (find, reproduce, patch, check) with the reproducing or the checking step *taken out*. It does not mean a wrong or careless plan.
- Much of the fall is one old model, DeepSeek-R1, which began to emit broken tool calls (349 cases in one setting). In one of the two settings DeepSeek-V3 fell only slightly.
- Changing the order of steps hardly mattered after chance was allowed for (38.3 to 38%, for the case reported). Adding early steps that did not suit the model could hurt.
- A good standard plan helped every model, and repeating it every five steps helped further.
- The counts of solved tasks per setting are in charts that I could not read as text, so I saw the statement and not the numbers.

Conditions: preprint; GPT-5 mini, DeepSeek-V3, DeepSeek-R1, Devstral-small; one tool; bug mending on public Python projects. The plan was four lines in a system prompt, not a project plan.

## 15b. Work from wishes that trickle in (2603.17104 v1, 17 Mar 2026)

**HOLDS.** The whole description at once gave a more faithful result on 16 of 20 papers with Claude Code (gap 0.116, p 0.0003) and on 14 of 20 with Codex (gap 0.071, p 0.012).

- With Codex the understanding of the design was not worse (3.242 against 3.245 of 4). What suffered was fitting the parts together. With Claude Code both suffered.
- An outside record of the project's decisions, given back to the agent before each turn, recovered 90% of the gap on Claude Code. That is the authors' own tool, tested on one platform.

Conditions: preprint, Purdue University. About 60 scripted requests per paper, scored by a model that was checked against two people. Implementing machine-learning papers; the authors say other software work may differ. The finding is not a reason to demand everything up front: the paper takes it as given that real work often cannot be described so.

## 16. Audit and feedback with action plans (Cochrane CD000259, 2025 update)

**HOLDS NARROWER.** The page supports it, but as a suggestion.

- The review compared studies that had action plans with studies that had not, and that comparison *suggested* larger effects with action plans. The authors call these analyses exploratory and ask for confirming research.
- The same comparison found **no** significant effect from plans developed jointly. The better-supported form is specific advice for improvement given with the feedback.
- "Contrary to expectations", repeated delivery went with a *smaller* effect.
- Other features named: data on the individual rather than the team, comparison with top performers, a trusted local champion, more than one form of delivery, and real room for improvement.
- The effect as a whole is modest: 6.2 points on average (95% interval 4.1 to 8.2), median 2.7. Moderate certainty.

Conditions: 292 randomised studies of health professionals, mostly doctors, mostly prescribing and test ordering; 39% at high risk of bias; literature to June 2020. Reviewed. I read the Cochrane page, not the full review.

Against using it for agents: it concerns changing the habits of people over time. An agent that starts each session anew has no habit to change unless the feedback is written where it will read it. That last point is mine, not the source's.

## Things nobody asked about

1. **Versions matter.** Of the arXiv links given, three pointed at a version that has since been replaced: claim 9 (v1, now v5), 10a's older paper (v1, now v2) and 15a (v1, now v3), each with changes noted above. Besides, claim 4's figures reversed their own order between versions. Cite the version number with the figure.
2. **Claims 11 and 12 fit together, and with 15b.** All three say that what lives only in the conversation gets lost, and that a written record put back in front of the agent restores much of it. Three separate groups, three methods. This is the best-supported line in the set.
3. **Claims 3, 8 and 13 share a pattern:** a single added sentence moves the fault from one side to the other. Each reports a price. None should be quoted without it.
4. **Asking for more words made judging worse** in claim 8, and more searching made support worse in claim 14.
5. **Nearly all of it is preprint work.** Reviewed: 7, 16, and the newest version of 9. Nothing here studied an agent that holds a named role over weeks in a real project. Claim 2 and part of claim 11 come from real sessions; the rest are benchmarks or built scenarios.
6. **Self-written skills did worse than none** (claim 4's source). That bears on any agent that writes its own instructions.

## How this was done

Pages were fetched as text from arxiv.org, cochrane.org and d.ucsd.edu. No paywall or bot check was met. The prototyping PDF could not be read by the web tool itself; the tool kept a copy in its own results folder and I extracted the text from that. Two web searches were made in general terms. One search summary was unreliable on claims 5 and 16, so I used the pages instead. Figures that exist only as charts were not read. Not searched systematically: contradicting studies for each claim; the one named under claim 5 came from a single search.

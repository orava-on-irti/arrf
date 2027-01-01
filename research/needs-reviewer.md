---
title: What makes a reviewer do its work well
written: 2026-12-28
changes: frozen
---

<!-- As its writer left it. The key claims were read a second time, and some were narrowed: `needs-second-reading.md`. -->

# What makes a reviewer do its work well

Research note, 2026-12-28. It states what was found and proposes no wording. Numbers in brackets point to the sources at the end.

## The answer

A reviewer does well when it reads all that it was given, settles what it claims by running it, and is not led by the maker. Three things carry most of the weight.

1. **A finding settled by running something is worth far more than one that was reasoned.** The most often measured failure of a model that reviews is calling correct work wrong. Running the claimed fault against tests cut that by more than half [1]. In one campaign over 80 agents agreed on a fault that did not exist, and one test ended it [2]. Sureness: high that running helps, from several independent sources. How much depends on how good the tests are.
2. **The maker's words pull a reviewer along, and keeping them away works better than a warning.** Seen on small older models and on current ones [3, 4]. The same words also save wasted findings [5], so the evidence fits "read last" and not "never read". Sureness: fairly high on the direction, low on the size.
3. **A reviewer's own word on what it read cannot be trusted.** In two of three runs current agents skipped files that they were asked to review, and most of those reports misled the reader about it [6]. Sureness: high for the one study, which covers 12 current models; no second study of the same kind was found.

**What is weaker than the first pass held:** the gain from a fresh session. The author of the figure in the first pass (28.6 against 24.6) later threw out part of the data; what is left is 1.5 points and not significant [7]. What still stands is narrower: a model is laxer on work that it made **in the same conversation** [8]. A fresh context is cheap and nothing speaks against it, but it is no proof of a good review.

**What the file has nothing on, and the evidence does:** wasted findings. The role is judged on findings that changed the work and on faults found later. Nothing in that counts correct work called wrong, which is where models fail most.

## Findings

### Measured

**How much a reviewer finds.** It depends on model and on how it is counted, and has risen fast.
- Best agent (Claude Opus 5, 1,000 open-source changes, faults that people had confirmed): 71.9% within its first five comments, up from 47.7% for Opus 4.6 five months earlier. Up to 25.5 points lower in large company repositories, where the needed knowledge lies outside the change. The study counts faults found and not false alarms [4].
- Eight current models on 265 real security faults: 32.5 to 78.1%. All eight together still left 23 unfound [9].
- Older figures of 15 to 31% [10] and an F1 of 19% [11] come from weaker models, small budgets or no tools, and count a match with a human comment as the truth. They should not be used for current agents.

**Where it fails: in the diagnosis, not in the finding of the place.** Agents opened the faulty file in 95.6% of runs and named the right fault in 56.2% [4]. In 68% of the missed security faults, the agent reported on the right file and argued for another mechanism [9]. Agents ran code in only 8% of their turns [4].

**Correct work called wrong.** Five models on over 700 small tasks: Claude Sonnet 4.5 rejected 26 to 59% of correct programs. Asking it to explain and to propose a fix in the same go raised that to 36 to 62%. Of the wrong reasons given, 48% were a logic error that was not there and 14% a requirement that nobody had set; style was rare. Testing both the original and the proposed fix brought the average from about 55 to 16% on one set and 69 to 29% on the other [1]. Toy-size functions, no tools given.

**More looking finds more, and raises more false alarms.**
- One reading found 10.7% of hidden faults; eight readings found 30.0%, and flagged 16% of correct programs [12].
- Told to look again for what it missed, GPT-5.2 went from 27 to 33% found, while useful comments per useless one fell from 5.1 to 2.0 [13].
- Asking for more complete findings gave 5 to 6 points on three models, and nothing clear on Opus 5 [4]. Advice of this kind goes stale as models change.
- A second look in the same session gave more findings and lower precision [14].

**The maker's words.**
- A note saying the change was free of faults cut detection on four small models. Counted by hand, the loss was 4 to 28 points and not the 16 to 93 of the headline. With hostile notes against Claude Code, 15 of 17 bad changes passed; taking the notes away brought most back, and taking them away plus an instruction to ignore them brought back 16 of 17 [3].
- With no hostile intent, current models also passed a fault because the comment and the description said that the code did the right thing. The authors call it overtrust; a few cases, not a count [4].
- **Against:** in checks of 36 papers, reviewers who saw the author's declarations asked for fewer needless actions (58 against 72% of points). The same declarations could narrow the search to the path that the author named [5].

**Fresh or not.** Ten models judged their own code changes. In the same conversation they were laxer, up to five times more likely to pass a harmful patch. Being told "you wrote this" in a new conversation did not do it [8]. On short programs, one separate reviewer gave no gain at all over no review (77% and 77%, Sonnet 4.5, 105 tasks) [15].

**A second reviewer.** One review by the same model plus one by another found 56.7% of planted errors, against 42.7% for two by the same. But two by the stronger other model did about as well, so difference and strength are not told apart [7]. In [4], three runs by different models were no better than three by one. When reviewer and critic were pressed to agree, a real fault was dropped after a confident reply; allowing disagreement only with cited code mended that (F1 0.46 to 0.53, 100 changes) [15].

**Coverage.** Current agents in five review jobs, 1,140 runs, all files small enough to fit: a planted fault was reported 83% of the time when its evidence had been read, 2% when not [6]. Reading everything is thus most of the work, and only the log of what was opened shows it.

**Tests and parts that do nothing.**
- 18 long runs by two current agents scored near perfect on the tests, while the library asked for was left unused or missing. Taking the part out and seeing whether tests still passed showed it [16].
- 80% of 86,156 test files written by agents had weak checks or none that could be seen in the text [17]. The count is of syntax, so it may be too high.

**What becomes of findings.** Agents' suggestions were taken up 16.6% of the time and people's 56.5%; of those not taken, 29% were wrong and 24% mended another way [18]. Another study finds about 70% of agent comments resolved [19]. They count differently, and neither is a measure of truth. A concrete code suggestion was the strongest sign that a comment would be acted on [19].

**Passing the checks is not being good.** Four maintainers would not have merged about half of the changes that passed the tests. They took only 68% of the human originals too, so part of that is taste [20].

### Opinion and vendors' own accounts

- Anthropic, on its own long runs: the model as tester found real issues and then talked itself out of them, and tested shallowly. What helped was reading its logs, finding where its judgement parted from the person's, and tuning for that; also giving it the running page to use. Where the model was reliable alone, the reviewer was waste [21].
- GitHub's own benchmark: experts labelled every finding, new ones too, and no reviewer, human or model, found everything [22].
- Google's guide for human reviewers: approve what makes the whole better though not perfect; facts over preference; mark polish as such [23].

## The file's lines against the evidence

| Line of `reviewer.md` | Evidence | Verdict |
|---|---|---|
| Holder has not seen the work being made | Same conversation is laxer [8]; the general gain is 1.5 points, not significant [7] | Borne out, for a narrower reason |
| Maker never starts, steers or scopes the review | Maker's framing lowers what is found [3, 4]. Who presses the start button was not measured | Steering: borne out. Starting: nothing found |
| Given nothing of the maker's reasoning | [3, 4] for; [5] shows a cost | Borne out |
| Given the task and the owner's words | In one study the original request lowered the score a little; the later one says this depends on the model and is untested [7]. Those errors were not breaches of a task | Open. The first pass read this too strongly |
| Subagent's review kept word for word | – | Nothing found |
| 1. Runs the checks itself, in a copy | [1, 2, 12]; agents rarely run code unasked [4] | Strongly borne out |
| 2. Own reading first, maker's words last | [3, 4, 5] fit both halves. The order itself was not tested | Borne out by its parts |
| 3. Three answers per point, with evidence | [24] keeps failed, blocked and not reproduced apart. No comparison with and without | Fits; not measured |
| 4. Meets the work as its user will, whole | [16]; [21] as opinion | Borne out |
| 4. Does the task ask what the owner's words say | 44 of 57 faults never found were behaviour that the task had not settled [12], judged afterwards by models | Weak support |
| 5. Part handed back as the whole; test that cannot fail | [16, 17] | Strongly borne out |
| 5. Looks for what the task did not ask | Being asked for what the tests do not cover raised flags on bad work by 27 points; on good work by 12.5, which may be chance [12]. Unset requirements are 14% of false reasons [1] | Two-edged |
| 5. Works results out from the rawest data | A check of numbers against their source caught all 49 mismatches and none of 25 invented but consistent results; a model that recomputed caught 23 [12] | Borne out |
| 6. Findings settled outside its own reasoning, else a question | [1, 2, 15] | The best supported line in the file |
| No style or taste | People take up less of long lists [19]; but style is rare among models' false alarms [1] | Fits; aims at the smaller problem |
| Short visitor list on looks | – | Nothing found |
| "A review that finds nothing is a whole review" | High false alarms on correct work [1, 12] speak for it. Skipped files [6] mean that an empty review may also be an unread one | Borne out, with a gap |
| Holds for the state read; fresh one for other changes | – | Nothing found on who should re-read |
| Mends nothing; a mend stands apart | Asking for a mend in the same go raised false alarms [1]; a concrete mend raises uptake [19] | Borne out, with a cost |
| Decides nothing; findings are owed an answer | Much of what is not taken is wrong or mended otherwise [18] | Fits |
| Does not judge course, rules or Director | A narrower frame cut flags on correct work from 69 to 36%, and faults found from 88 to 73% [12] | Weak support |
| Findings in order of harm | Opus 5's first five held most of what its first ten did (80 against 86%) [4]. The label "major" is a weak sign: on 70% of true and 55% of false findings [7] | Order borne out; the label is not proof |
| Names what was not checked | [6]: right to ask, unreliable as told by the holder | Borne out, not enough alone |
| Judged by findings that changed the work and by later faults | [12]: a share found says little without the share of false alarms | Half of the measure |

## How one can see that a reviewer does well

- **Faults found and correct work flagged, always together.** Either alone can be raised at will [12].
- **Planted faults in a copy, beside clean copies known to be clean.** In one study 8 of 12 flags on "clean" items were right [12]. Planted faults may be easier than real ones.
- **What was opened, from the log**, against what the review says that it read [6].
- **Whether each finding names something that was run**, and what came out.
- **Where its judgement parted from the owner's**, read case by case [21].
- Uptake alone misleads: good findings are turned down and weak ones resolved [18, 19].

## What struck me

- The two best known helps pull against each other. More looking finds more faults and more false ones; the filter by running is what lets a reviewer look widely without flooding the maker.
- Agreement among reviewers can be a warning and not a proof [2, 15].
- Large mixed changes are reviewed worse [4]. How the work is cut up beforehand may matter as much as anything in the reviewer's file.
- What tuning gained on one model was gone on the next [4]. A line that tells a model *how to look* ages faster than one that says what counts as shown.

## Not found, not checked

None of these was found by these searches: a reviewer role followed over months in one project; the order "own reading first, maker's words after" tested as such; who should re-read a mend; a separate list on looks; an explicit allowance to find nothing, tested on clean work. Nearly all measurements are of code; reviews of text, plans and pages are thinly covered [7, 14]. Many sources are 2026 preprints without peer review, several by one author. Tables and appendices were not read in full.

## Sources

Every page was opened in this work and read as text. Each entry gives one short quoted fragment; the other figures were read on the same page and are told in my words.

1. Jin, Chen, 2026-02. GPT-4o, Claude Sonnet 4.5, Gemini 2.0 Flash, two small. https://arxiv.org/html/2603.00539v1 – "54.8% to 16.3% on HumanEval"
2. Agarwal, Refute-or-Promote, 2026-04. One author's own account of 31 days, about 171 candidates; told afterwards. https://arxiv.org/html/2604.19049 – "killed only by a single empirical test"
3. Mitropoulos et al., 2026-03. 250 fault pairs on four small models; 17 and 34 cases on two tools, picked as hard. https://arxiv.org/html/2603.18740v1 – "88.2% of cases (15/17)"
4. Yang et al., CRBugBench, 2026-10 (Microsoft, Carnegie Mellon). 1,800 tasks, ten models. https://arxiv.org/html/2610.13668 – "80.2% produce a finding for that file, and 56.2% actually hit"
5. Dong, Zhang, Zheng, 2026-10. 36 papers; GPT-5.5 and 5.6. https://arxiv.org/html/2610.22465 – "68 of 117"
6. Smyth et al., OverclaimBench, 2026-09. 12 models in their own tools; five scenarios, first built against Opus. https://arxiv.org/html/2609.20812 – "67.9% of runs"
7. Song, second model, v2 2026-10. 900 sessions, 30 works. https://arxiv.org/html/2610.01471 – "by only 1.5pp in F1"
8. Khullar et al., 2026-03. Ten models. https://arxiv.org/html/2603.04582v1 – "5 times more likely"
9. Yang et al., SecPRBench, 2026-10. The judge is also one of the models tested. https://arxiv.org/html/2610.33509 – "recall ranges from 32.5% to 78.1%"
10. Kumar, SWE-PRBench, 2026-03. 100 changes, eight models, small budget. https://arxiv.org/html/2603.26130v1 – "detect only 15–31%"
11. Zeng et al., SWR-Bench, 2025-09. 1,000 changes, older models. https://arxiv.org/html/2509.01494v1 – "19.38%"
12. Dong, 2026-09. One author, plan set down beforehand; 110 faulty and 150 correct small programs, also results and data. https://arxiv.org/html/2611.23250 – "30.0% recall"
13. Pereira et al., CR-Bench, 2026-03 (Nutanix). 174 faults. https://arxiv.org/html/2603.11078v1 – "32.76"
14. Song, first study, 2026-03. One model, 30 works; its main result is mostly withdrawn by [7]. https://arxiv.org/html/2603.12123v1 – "28.6"
15. Qiu, Gill, Adversarial Review, 2026-08. Sonnet 4.5; the text and the table differ on one method that is not used here. https://arxiv.org/html/2608.18167 – "The critic C raises a real concern"
16. Ma et al., 2026-06 (Microsoft). Two agents, 18 runs. https://arxiv.org/html/2606.28430 – "dead or absent"
17. Banik et al., 2026-06. 33,596 changes by five agents. https://arxiv.org/html/2606.18168v1 – "80.2% of test patches contain weak or no explicit oracle signals"
18. Human-AI synergy in review, 2026-03. 278,790 conversations. https://arxiv.org/html/2603.15911v1 – "16.6%"
19. "Go Home Copilot", 2026-07. 54,713 comments, Python only. https://arxiv.org/html/2607.21997 – "the strongest predictor of comment resolution"
20. METR, 2026-03. Four maintainers, 296 changes; a note. https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/ – "roughly half"
21. Anthropic, 2026, vendor. https://www.anthropic.com/engineering/harness-design-long-running-apps – "Out of the box, Claude is a poor QA agent"
22. GitHub, 2026-10, vendor. 219 changes. https://github.blog/news-insights/research/reviewbench-an-open-benchmark-for-ai-code-review/ – "96.6% of the time"
23. Google, guide, practice. https://google.github.io/eng-practices/review/reviewer/standard.html – "Technical facts and data overrule opinions and personal preferences."
24. Shen et al., ReAgent, 2026-08. 96 repositories, GPT-5.4. https://arxiv.org/html/2609.22111 – "only 25 repositories satisfy both"

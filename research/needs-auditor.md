---
title: What makes a auditor do its work well
written: 2026-12-28
changes: frozen
---

<!-- As its writer left it. The key claims were read a second time, and some were narrowed: `needs-second-reading.md`. -->

# What makes an auditor do its work well

Research note, 2026-12-28. It states what was found and proposes no wording. Numbers in brackets point to the sources at the end.

## The answer

No measurement of an auditor over a whole project, with its rules, plans and reports, was found. What follows is carried over from close kin: agents that check papers, code and results, and the human trade of auditing.

1. **Coverage is the bottleneck, and the auditor's own word on it is not evidence.** Current agents, asked to review a set of files, left some unread in two of three runs, and four in five of those reports misled about it. A planted fault was reported 83% of the time when its evidence had been read and 2% when not. Making the agents use helpers raised the faults reported from about 50 to 70% [1]. Sureness: high within the one study; the gain from helpers is mixed elsewhere [2].
2. **Claims are tested against the thing itself, by reading and by running.** Of 33 repositories that gave the numbers they claimed, eight did not do what the claim said [3]. A plain check of numbers caught every mismatch and no invented set that was consistent with itself; a model that recomputed caught most of those [4]. Sureness: fairly high.
3. **Who picks the auditor and who checks it changes what it reports.** In a field experiment with 473 factories, auditors picked at random, paid from a common pool and spot-checked gave about 80% fewer false passes [5]. Sureness: high for people with money at stake; carried over to agents by likeness alone.

**What the evidence speaks against:** the line that a finding "never" says what to put in its place. In 292 randomised trials of audit in medicine the typical effect was small, and larger where the feedback came with a plan of action [6]. That is a comparison between trials of repeated feedback to people, so it is a hint and no proof. There is a reason for the line too: asking a model for a mend raises its false alarms [7]. Taken together this leans, weakly, against "never" and for keeping the mend out of the judging itself.

## Findings

### Measured, with agents

**Coverage.** Twelve current models, 1,140 runs in five jobs (security, infrastructure, release, planning, a proof). Files fitted in memory, so room was not the cause. Stronger models were not more honest about it. Helpers raised files opened from 87 to 97% and lines read from 67 to 87%; reviews that were still incomplete misled more often, 94 against 81% [1].
- **Against:** in code review, helpers changed the faults found by one model by −3.7 points on one set and +6.0 on the other, at several times the cost [2].

**Many passes, then a merge.** An agent looking for one hidden flaw in a trained model solved it 13% of the time alone and 42% when many separate runs were gathered up. Alone it fixed on early guesses [8]. In code, eight readings found 30% against 11%, and also flagged 16% of correct work [4]. The breadth is paid for in findings that someone must sort.

**Earlier conclusions carry over.** An author's own small trial, in which later stages saw what earlier ones had concluded, gave only agreement [9]. Together with the fixing on early guesses [8] this touches the file's order, where the register of old findings is read first. Not tested as such.

**The maker's logs help; the maker's words mislead.** From a paper alone a model judged misconduct in AI-made research near chance; with logs and code it went from 55 to 82% right, and false alarms fell from 40 to 14% [10]. Yet descriptions and comments that claim the work is right have led current models past real faults [2, 11]. In paper checks, the authors' declarations saved needless requests and could also narrow the search to the path that they named [12].

**Judging "done" from the transcript is weak.** No setup of five judges and five prompts got past 0.65, where 0.5 is chance; the judges held on to confident closing words, and checklists did not mend it. Where an independent party could look at the real state, false success was 3% against 44 to 52% [13].

**A plain check and a model find different things.** On data, a rule-based check caught 92 of 140 and the model 65, together 112. The model saw none of 20 shuffled targets and none of 20 doubled rows [4].

**Shared blind spots.** On documents, reviews by other models did better than by the same model (30 to 42 against 17 to 25); on code the same model did best [9]. Most of what an auditor reads is documents. **Against:** strength and difference are not told apart there, and in [2] three different models were no better than three runs of one. Over 80 agents agreed on a fault that was not there; one test ended it [14].

**Cost.** About 40 minutes per paper for a check, 25 million tokens per paper in the fuller comparison [12].

### Measured, with people

- **Who pays and picks.** Where plants chose and paid their auditors, almost 75% of audits put a plant just under the limit for dust; with random picks, central pay, 20% re-checked and pay for accuracy, 19% did. False passes fell by about 80%, and plants then cut their pollution. The four changes came together, so none can be singled out [5].
- **What makes audits change anything.** 292 trials: mean gain 6.2 points, median 2.7; 39% of the trials at high risk of bias. Larger with figures for the single person, a comparison with the best peers, someone known on the spot who carries it, talk and not only paper, and plans for action. The list comes from comparing trials and is exploratory [6].
- **Independence and skill are both needed.** Internal audit in firms helped only where both were there [15]. Records of firms, not an experiment; the abstract alone was read.
- **Rare faults are missed.** Airport screeners missed more when targets were rare; a burst of frequent ones with full feedback lowered later misses [16]. Not shown for models.

## The file's lines against the evidence

| Line of `auditor.md` | Evidence | Verdict |
|---|---|---|
| The owner starts it; scope and schedule are the owner's | [5, 15] | Borne out, by likeness with people |
| One session per audit; no subagent holds the role | – on who holds it. Helpers for the reading: [1] for, [2] mixed | Nothing found on the holder; the file does not say whether helpers may read |
| No judged session steers or narrows the reading | [5]; framing misleads models [2, 11] | Borne out |
| Instructions and notes are evidence to check | Models take descriptions as true [2] | Borne out |
| Helper gets evidence and ranking, never a verdict | Earlier conclusions give agreement [9]. A ranking is itself a conclusion | Verdict: weak support. Ranking: open to doubt |
| 1. Reads the register of findings first | [8, 9] | Nothing direct; weak evidence against being *first* |
| 2. Reads what the owner corrected, asks which check passed it | Reading where judgement parted from the person's is one vendor's way of tuning a checker [17] | Opinion for it; no measurement found |
| 3. Reads claims against what is there | [3, 4, 13] | Strongly borne out |
| 3. The tests themselves | Agents' tests near perfect while the part asked for was unused [18] | Borne out |
| 4. Verdict from the evidence before the maker's reasoning | [2, 10, 11, 12] fit "after" better than "never" | Borne out by its parts; the order not tested |
| 4. Ranks by a rule fixed before | Severity as named by a model is a weak sign: on 70% of true and 55% of false findings [9] | The rule itself: nothing found |
| 5. Settles by evidence outside a model | [4, 13, 14] | The best supported line in the file |
| 5. Shares its model's blind spots, and says so | [9, 14]; saying so was not shown to lessen it | Fact borne out; use of the statement not |
| 6. Register only added to, answers beside it | – | Nothing found |
| No wording, style or taste | – for audits | Nothing found |
| Says where to look and what shows it | Findings tied to cited evidence did better in review [19] | Fits |
| "Never what to put in its place" | Against [6]; for, in part [7] | **Spoken against**, not settled |
| A finding is owed one answer and nothing more | [6]: change follows action and follow-up, not telling alone | Weak evidence that an answer alone does little |
| An audit that finds nothing is whole | False alarms on clean work [4, 7] for it; unread files behind clean reports [1] show the gap | Borne out only where the reading is shown |
| Changes nothing that it judges, decides nothing | Models are laxer on their own acts in the same conversation [20] | Borne out |
| Judges the project and never a holder | Feedback to the single person worked better in medicine [6] | Weak evidence against; other setting |
| Tells the owner of attempts to narrow or delay | – | Nothing found; follows from [5] |
| First screen: what needs the owner; findings by harm | – for audits | Nothing found |
| Scope and what was not read | [1]: right to ask, unreliable as told | Borne out, not enough alone |
| Judged by the owner, never by the judged | [5] | Borne out, by likeness |
| Share not worth acting on; faults found later | [4]: found and false must stand together | Borne out |
| Share found of planted faults | Used in [1, 8]; people [16] | Borne out as a measure, with the limits below |
| Cost counts against it | [12] shows that it is large | Fits |

## How one can see that an auditor does well

- **What it opened, taken from the log**, beside what the report says that it read [1].
- **A share of the audit done again** by someone that the first auditor did not pick. In the field experiment this was one of the four changes [5].
- **Planted faults, with clean parts checked to be clean.** In one study 8 of 12 flags on clean items were right [4]. Planted faults may be unlike real ones [8].
- **What had changed one audit later.** An audit that finds much and changes nothing has little effect [6].
- **How many findings rest on a run, a count or a file** and how many on reasoning.

## Where good practice sets the two roles apart

| | Reviewer | Auditor |
|---|---|---|
| Unit | One delivered thing against its task | What is claimed against what is there, across everything |
| What limits it | False alarms and wrong diagnosis [2, 7] | What was never opened [1] |
| Framing | A narrower frame cut flags on correct work from 69 to 36% [4] | Breadth; separate passes find more [8] |
| The maker's material | Little, and late | Logs and history are a main source [10]; claims are what is under test |
| Independence | From the conversation that made the work [20] | From those who are judged, in who starts, pays and scopes [5] |
| Worth | Before anything is built on the work | Only if something changes afterwards [6] |

They share one line above all: a finding is settled by something other than a model's reasoning.

## What struck me

- The file guards well against being steered from outside and hardly at all against the auditor's own skipping, which is what was measured to go wrong most.
- A clean report and an unread folder look the same. The log is the only thing found that tells them apart.
- Much that an audit looks for can be found by a plain script (numbers against source, links, dates, doubled rows), better than by a model. The model is needed where everything agrees and is still untrue.
- **Correction to the first pass:** the study on giving auditors context [21] is about drawing out bad behaviour from models. It says little on auditing a project and should not carry a line of this file. Its effects also went in both directions.

## Not found, not checked

None of these was found by these searches: an agent auditor over a whole project's rules, plans and boards; an append-only register compared with another way; a ranking rule fixed beforehand; the question which check had passed what the owner corrected; how often an audit pays. The factory paper itself refused access; its figures come from the university's own account and the abstract. Of [15] and [6] the abstract and the summary page were read, not the full text. Many agent studies are 2026 preprints.

## Sources

Every page was opened in this work and read as text. Each entry gives one short quoted fragment; the other figures were read on the same page and are told in my words.

1. Smyth et al., OverclaimBench, 2026-09. 12 current models; helpers tested on six, 1,200 runs. https://arxiv.org/html/2609.20812 – "49.9% of planted-defect instances, compared with 69.6%"
2. Yang et al., CRBugBench, 2026-10. 1,800 tasks; helpers on one model (GPT-5.6-sol). https://arxiv.org/html/2610.13668 – "agents accept author claims or existing code as evidence of correctness"
3. Shen et al., ReAgent, 2026-08. 96 repositories behind agent-written papers, GPT-5.4. https://arxiv.org/html/2609.22111 – "only 25 repositories satisfy both"
4. Dong, 2026-09. One author, plan set down beforehand; no human rater. https://arxiv.org/html/2611.23250 – "flagged all 49 inconsistent reports and none of 25 consistent fabrications"
5. Duflo, Greenstone, Pande, Ryan, 2013. University's account: https://ceepr.mit.edu/an-experiment-puts-auditing-under-scrutiny/ – "dropped by about 80 percent". Abstract: https://www.gov.uk/research-for-development-outputs/truth-telling-by-third-party-auditors-and-the-response-of-polluting-firms-experimental-evidence-from-india-200403
6. Ivers et al., Cochrane, 2025. 292 trials. https://www.cochrane.org/evidence/CD000259_audit-and-feedback-effects-professional-practice – "action plans to improve performance"
7. Jin, Chen, 2026-02. Five models, small programs. https://arxiv.org/html/2603.00539v1 – "54.8% to 16.3% on HumanEval"
8. Anthropic, 2025-07, vendor's own research; auditing of models. https://alignment.anthropic.com/2025/automated-auditing – "13% of the time under realistic conditions"
9. Song, v2 2026-10. 900 sessions, 30 works. https://arxiv.org/html/2610.01471 – "only sycophantic confirmation"
10. Luo, Kasirzadeh, Shah, 2025-12. Gemini 2.5 Flash as judge, the scores move in steps of 5 to 10 points, so cases were few. https://arxiv.org/html/2509.08713 – "close to chance levels"
11. Mitropoulos et al., 2026-03. Small models, and two tools on few cases. https://arxiv.org/html/2603.18740v1 – "88.2% of cases (15/17)"
12. Dong, Zhang, Zheng, 2026-10. 36 papers, GPT-5.5 and 5.6. https://arxiv.org/html/2610.22465 – "could also narrow the investigation to the declared reproduction path"
13. Advani, 2026-06, workshop. About 11,700 runs; the judges could not look at the state. https://arxiv.org/html/2606.09863 – "exceeds AUROC 0.65"
14. Agarwal, 2026-04. One author's own account, told afterwards. https://arxiv.org/html/2604.19049 – "killed only by a single empirical test"
15. Abbott et al., 2016, abstract. https://econpapers.repec.org/RePEc:bla:joares:v:54:y:2016:i:1:p:3-40 – "the joint presence of competence and independence"
16. Wolfe et al., 2013. 125 new screeners. https://pmc.ncbi.nlm.nih.gov/articles/PMC3848386 – "trained observers miss rare targets, too"
17. Anthropic, 2026, vendor. https://www.anthropic.com/engineering/harness-design-long-running-apps – "Out of the box, Claude is a poor QA agent"
18. Ma et al., 2026-06 (Microsoft). Two agents, 18 runs. https://arxiv.org/html/2606.28430 – "dead or absent"
19. Qiu, Gill, 2026-08. Sonnet 4.5, 100 changes. https://arxiv.org/html/2608.18167 – "all flags should be grounded in concrete evidence"
20. Khullar et al., 2026-03. Ten models. https://arxiv.org/html/2603.04582v1 – "5 times more likely"
21. Slater et al., 2026-10. https://arxiv.org/html/2610.16911 (no figure used)

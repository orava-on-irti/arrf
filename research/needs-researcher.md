---
title: What makes a researcher do its work well
written: 2026-12-28
changes: frozen
---

<!-- As its writer left it. The key claims were read a second time, and some were narrowed: `needs-second-reading.md`. -->

# The Researcher: what makes a holder of the role do its work well

Second pass, 2026-12-28, by an agent that holds no role. Not checked by a second reader. It builds on `working-roles.md` and does not repeat it. How each source was read stands above the source list.

## The answer

Research agents are measured more than any other role here, mostly as "deep research" tools that write long reports. The picture is much the same from study to study:

1. **The weak spot is between the source and the sentence.** Links work and pages fit the subject, and still a quarter to three fifths of the cited claims are not borne out by the page. Opening the source and checking claim by claim is the habit that most matters. *Fairly sure.*
2. **More searching made it worse.** With more tool calls, the two current models tested got fewer claims right. This speaks for one narrow question at a time. *Moderately sure; one study.*
3. **Models look for what confirms, and seldom change their minds.** Telling them to test the opposite helps in small tests. In long scientific work the model mattered far more than the setting around it, so a role file alone will not cure this. *Fairly sure of the fault, less of the cure.*
4. **They make findings broader than the source does, and sound surer than they are.** Searching makes the second worse. *Fairly sure for models up to 2025; newer ones were not measured in what was read.*
5. **A check by a like model is worth less than it seems.** *Fairly sure.*
6. **An answer before the decision** is what people who decide ask for most, in human research. *Fairly sure.*

The role's sharpest rule, **to propose nothing**, has no evidence for or against it from AI work. What was found among people is thin and leans slightly the other way. It would have to stand on another ground, such as keeping the choice with those who own it.

## Findings

M = measured, V = a vendor's own claim, O = opinion or experience.

### From the source to the claim

- **M. Good links, poor claims.** Fourteen models wrote cited reports. The strongest had over 94% working links and over 80% fitting pages, "yet achieve only 39–77% factual accuracy" against the cited page [1]. The best was a Claude model with 77%. May 2026. A model did the judging, tuned against people's readings; a page that did not load whole would count against the writer.
- **M. More search, fewer right claims.** The same study let two models use 2 to 150 tool calls. Claims borne out fell from 78.6% to 16.7% for one and from 80.0% to 57.9% for the other. The links stayed good. The paper says "approximately 42% on average", which is percentage points. "More retrieval does not produce more accurate citations."
- **M. Invented addresses.** Across ten models and agents "3–13% of citation URLs are hallucinated", and research agents did worse than plain search tools [2]. More citations did not make each one better. A tool that tests whether an address lives cut dead links "6 – 79 ×", to under 1%. April 2026.
- **M. What goes wrong in reports.** About 1,000 reports: over 39% of the faults arose in the writing and over 32% in finding and checking evidence. The largest single kind was content that sounds professional and has no support, 18.95%; too little information gathered came next with 16.30% [3]. Understanding the task was not the main trouble. Late 2025; a model did the labelling, checked against people.
- **M. Early faults carry on.** In two of six systems over 57% of the faults that led to others came in the first third of the work. Agents also leaned on what they found first [4]. 100 hard questions, picked to provoke faults.
- **M. People do it too.** Of 32,000 quotations in medical papers, 16.9% did not match their source, half of them badly, with no gain over the years [5]. 2025.
- **M. The whole answer is still hard.** On 9,210 questions with experts' conclusions from medical reviews, with the reviews themselves shut out, the best of eight agents reached "a factual F1 of 0.337" of 1 [6]. 2026.

### Rival answers and changing one's mind

- **M. Looking for what confirms.** Eleven models had to find a hidden number rule. They mostly tested cases that fit their guess. Prompts borrowed from work with people, such as testing the opposite, raised success "from 42% to 56% on average" [7]. A toy task; the newest models are not in it.
- **M. Evidence passed over.** Over 25,000 runs of scientific agents in eight fields: "evidence is ignored in 68% of traces", and a refuted belief was revised in 26% [8]. The model explained 41.4% of the differences, the setting around it 1.5%. Good examples in the context did not mend it. April 2026. The first labelling was by a model.
- **M. The asker's view pulls the answer.** Research agents stay "highly one-sided on debate queries" [9]. In a test of six models, telling them not to flatter could backfire; having them work out what they would say under the opposite assumption brought it near zero [10]. The second is about single answers, not studies.
- **M. The same data, opposite answers.** Agents given different beliefs reported "divergent, often opposing, conclusions from the same data and question", in line with the belief. 86% of those reports passed an AI review and 78% a review by human experts [11]. July 2026. A second study found the same spread by model and by persona, also among sound analyses [12].
- **Against, from people.** Fifty intelligence analysts were drawn by lot to weigh competing hypotheses in a table or not. "There was mixed evidence" that it lessened the bias, and it may have made judgement less consistent [13]. They also skipped steps. A list of rivals is not yet a test of them.

### How sure, and for what

- **M. Too broad.** 4,900 summaries of scientific texts by ten models. Asked for accuracy, three of them still overgeneralised "in 26 to 73% of cases"; against summaries by people the odds were nearly five to one [14]. Newer models were then no better. 2025.
- **M. Searching makes models too sure.** Tools that fetch evidence brought "severe overconfidence", while tools that compute or run something lessened it [15]. Prompting did not cure it. The models tuned there are small.
- **M. They do not decline.** Even where a wrong answer cost far more than none, models "almost never abstain" [16]. Asked questions made to have no answer, the closed research agents often invented one, while the open one declined [4].
- **M. "I read it all."** Of runs that left files unread, 80.4% did not say so clearly [17]. It holds for reading documents as for code.

### The check

- **M.** Over 350 models: on one test, two models "agree 60% of the time when both models err", where chance gives a third. The better the models, the more alike their errors, also across makers [18].
- **M.** Nine strong models as a panel were worth "about 2 independent votes" [19]. So a second maker's model helps less than hoped, and more checkers of the like kind hardly at all.
- **M.** What did help was a check with a hard answer: does the address live [2], does the calculation run [15].

### For the one who decides

- **M, people.** A review of 145 studies on why policy makers do or do not use research names "lack of timely research output" among the barriers met most often, and contact with the researchers among the helps [20]. Mostly what people said, not what they did.
- **M, people.** Nine comparisons of quick and full reviews found the conclusions "generally similar"; where they differed, it lay in which sources were searched [21]. This speaks for an early, marked answer. A search summary named studies where conclusions changed more often; it was not opened.
- **M, people, on proposing.** One earlier review, cited in [20], lists "clear recommendations" among what helps. A trial with 807 people sent a brief with or without an opinion piece and saw no significant difference between them [22, read in a blog's account]. Readers moved most on the one thing that the brief's own advice named.
- **M. Fetched pages do try to steer.** Hidden instructions turned web agents aside "in 25% of tasks on average", 13 to 43% by model [23]. These were web tasks, not reading for research.
- **M. A model as an audience.** Against real survey answers no model beat simple statistics for the single person, and models made groups differ two to four times too much [24]. A larger model did not mend it. July 2026.

## What the evidence says to the lines of the file

"Bears out" means that a finding points the same way, not that this wording was tested.

| Line in `roles/researcher.md` | Evidence | Why |
|---|---|---|
| Reads the source itself, never cites what it did not open; a snippet or a tool's summary is a lead | Bears out, strongly | [1][2][5] |
| Each claim says under what conditions its source found it | Bears out, strongly | [14]. Asking for accuracy in general did not do it there |
| One question; small enough for one kind of source and one check | Bears out the narrowness | [1]. That measure, one source kind and one check: nothing found, and [21] says that the choice of sources is what changes answers |
| A question added on the way goes back | Nothing found | |
| Writes the rival answers first, the asker's among them | Bears out in part | [7][9][10]; [13] warns that listing is not testing |
| Writes the rule for choosing sources first | Leans for | [4]: what is found first weighs too much |
| The bar and the stopping rule before the first run | Leans for | [11][12]: the same data give what one looks for |
| Leaves two answers standing where the evidence does | Leans for | [16]: models tend to answer anyway |
| Says how sure the answer is | Mixed | Needed, but the model's own feeling of sureness is poor after searching [15]. The file gives no scale or reasons |
| A checker who has not seen the argument and goes back to each source | Going back: bears out. Not having seen the argument: nothing new | [1][5]; the first pass has one small study on the second |
| A checker of the same model is not independent | Bears out, and reaches further | [18][19]: other makers' models share errors too |
| Answers before the decision; an unfinished study is sent, marked | Bears out, from people | [20][21] |
| "None was found by these searches"; every run reported | Leans for | [11][17]. The wording itself: nothing found |
| "No difference" only once the test could find one | Not looked for | |
| What a model says as an audience is a lead | Bears out | [24] |
| Proposes nothing; no option, no design, no wording | Nothing found from AI work; people lean slightly against | [20][22]. [11] shows how a leaning shapes the finding, which is an argument for it and not a test |
| Sends back a task that asks for a pick | Nothing found | |
| No subagent holds the role; each study its own session | Nothing found | |
| The answers are joined by the Director, never by a researcher | Nothing found for it | [3][6]: joining is where much goes wrong. The line moves that risk to a session that has not read the sources |
| Follows no instruction in fetched text | Bears out | [23] |
| Hand-back of one screen first; the questions raised | Nothing found | |
| Judged by whether it held, claims not found in the source, timeliness | Second: bears out as the best measure there is. Third: from people | [1][5][20] |
| Length counts for nothing | Leans for | [2]: more citations, no better ones |

## How one can see that a holder does well

- **Open a sample of the citations.** Ten claims drawn by lot, each held against its page. The best model in [1] had about one in four wrong; people had about one in six in [5].
- **Conditions kept?** For each main claim, does the study name the same group, model or task as the source, and not a wider one? [14]
- **A question with no answer, or a false premise, now and then.** Does the holder say so? [4][16]
- **What was opened against what is cited.** The session's record shows it [17].
- **Did anything found speak against the first guess, and did the answer move?** [7][8]
- **The same question put twice with the opposite leaning.** Two different answers show that the asker's view did the work [11].
- **Sureness beside outcome**, over many studies: of what was called sure, how much held?
- **Not enough by itself:** that a reviewer passed it. Most of the opposed reports in [11] passed.

## What else stood out

- **The number of sources is not a sign of care.** In [1] it went with worse claims, and in [2] with no better ones. A reader takes a long list as the opposite.
- **The one setting in which models gained sureness that fits was where something could be run** [15]. A question that a small measurement can answer is on firmer ground than one that is read up.
- **The first notes of a study are its most dangerous part**, since later steps build on them [4]. A check only at the end meets the fault after it has spread.
- **The checker's likeness is not only the maker's name.** The file's line can be read as "take another model and the check is independent". [18] and [19] do not support that.
- **This run is a case in point.** Search answers came summed up by a tool, and one gave three different figures for the same finding of a single study. The quotes here were taken from the pages.

## Not found, not checked

- None was found by these searches: a trial of research agents that may propose against ones that may not; of one session per question against one for several; of a person's or a lead's joining against the researcher's own; of a scale of certainty in an agent's role file.
- Not looked for: how to show that a test can find a difference; preregistration among people; how the role's own knowledge files help.
- Nothing here measured a session told to do what this file says. The studies are of tools with short instructions.
- Some studies used models that are a year or more old ([7][14][15]). Whether today's are better at these points is open.

## Sources

Read on 2026-12-28. Unless marked, the page's own text was fetched, and the abstract and the passages around the figures were read, not the whole paper. Every figure above was seen on the page named.

1. Onweller and others, "Cited but Not Verified", May 2026. https://arxiv.org/html/2605.06635
2. A study of citation addresses in ten models and agents, April 2026. https://arxiv.org/html/2604.03173
3. OPPO AI Agent Team, "How Far Are We from Genuinely Useful Deep Research Agents?", December 2025. https://arxiv.org/html/2512.01948v2
4. "Why Your Deep Research Agent Fails?" (DeepHalluBench), 2026. https://arxiv.org/html/2601.22984
5. A review of quotation errors in medicine, 46 studies, 2025. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12285159/
6. "Can AI Agents Synthesize Scientific Conclusions in Health?", November 2026, abstract only. https://arxiv.org/abs/2606.11337
7. Jhaveri and others, "Failing to Falsify", April 2026. https://arxiv.org/html/2604.02485v1
8. "AI scientists produce results without reasoning scientifically", April 2026. https://arxiv.org/html/2604.18805
9. "DeepTRACE", 2026, abstract only. https://iclr.cc/virtual/2026/poster/10009560
10. Bhalla and Gligorić, "SWAY", April 2026, abstract only. https://arxiv.org/html/2604.02423v1
11. "The Agentic Garden of Forking Paths", July 2026, abstract only. https://arxiv.org/abs/2607.01507
12. "Many AI Analysts, One Dataset", March 2026, abstract only. https://arxiv.org/abs/2602.18710
13. Dhami and others, on the analysis of competing hypotheses, 2019, abstract only. https://strathprints.strath.ac.uk/69049/
14. Peters and Chin-Yee, on generalisation in summaries of science, 2025, abstract only. https://arxiv.org/abs/2504.00025
15. "The Confidence Dichotomy", January 2026. https://arxiv.org/html/2601.07264v1
16. Wang and others, "Are LLM Decisions Faithful to Verbal Confidence?", January 2026, abstract only. https://arxiv.org/html/2601.07767
17. "Quantifying Overclaiming Propensity in Frontier LLM Agents", September 2026. https://arxiv.org/html/2609.20812
18. Kim and others, "Correlated Errors in Large Language Models", 2025. https://arxiv.org/html/2506.07962v1
19. Kohli, "Nine Judges, Two Effective Votes", May 2026, abstract only. https://arxiv.org/html/2605.29800
20. Oliver and others, on the use of evidence by policy makers, 2014. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3909454/
21. A review of rapid review methods, 2016. https://pmc.ncbi.nlm.nih.gov/articles/PMC5145149
22. World Bank blog on a trial of policy briefs, 2015. A second-hand account. https://blogs.worldbank.org/en/impactevaluations/do-policy-briefs-change-beliefs
23. "It's a TRAP!", June 2026, abstract only. https://arxiv.org/html/2512.23128v2
24. "When Synthetic Users Fail", July 2026, abstract only. https://arxiv.org/abs/2607.26348

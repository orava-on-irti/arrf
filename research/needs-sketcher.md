---
title: What makes a sketcher do its work well
written: 2026-12-28
changes: frozen
---

<!-- As its writer left it. The key claims were read a second time, and some were narrowed: `needs-second-reading.md`. -->

# What makes a Sketcher do its work well

Written 2026-12-28 by a research agent that holds no role. No second reader has checked it. It builds on `working-roles.md`.

**How to read the marks.** [M] measured. [V] a vendor on its own product. [O] opinion. [S] seen only in a search summary, not opened. Everything else was opened in this run as page text and read in the passages that matter, not end to end. Figures are given with their place on the page and mostly not quoted, because I keep to one short quotation per text. pp = percentage points.

## The answer

1. **Sameness is the Sketcher's own fault, and it is strong in today's models.** Sketches made apart from each other with the same brief come back alike. Being blind to each other does not make them different. *Sure.*
2. **What makes them different is that the starting points are laid out first, far apart, in one planning step**, and each sketch is then made from one of them. Of three current models, two gave their widest spread this way, and the third did as well as with any other way. *Fairly sure: measured on stories, uses of objects and slogans, not on designs.*
3. **Showing several beats showing one**, for the honesty of the reaction and for what is made afterwards. Making several and showing one brought no gain. *Fairly sure: two small studies with people, 2006 and 2011.*
4. **"A field far from this one" is the weakest of the named starting points.** The best field study found near sources did better. *Fairly sure for people; not tested on models.*
5. **Holding back what was turned down is not settled.** People stick to examples they have seen. Current models, told to move away from ideas they were shown, did so well. *Unsure, and the evidence points both ways.*
6. **"The cheapest form" has lost some of its ground.** Professionals in 2026 preferred polished output even at an early stage. A model also makes polish cheaply, so cheap and rough are no longer the same thing. *Unsure.*
7. **What a sketch's text says of the sketch is often not in the sketch**: about a quarter of the stated reasons in one test. *Fairly sure for screens.*

No study was found of a sketching role for AI agents, or of whether wider sketches lead to a better built thing when a model draws them.

## Findings

### Good work against weak work

- **Several shown together.** [M] 48 people judged paper designs of one device, one alone or three together. The same design scored higher when seen alone (for example 9.08 against 8.13), and got more praise and less criticism. The people did *not* give better ideas for improvement when they saw three (Table 1, Table 2). *Against it:* the comments come from 24 tapes, students, one device; criticism rose significantly for one design of three (2006) [1].
- **Several made and several shown.** [M] 84 people in pairs made advertisements. Those who made three and shared all three got more clicks and higher ratings than those who made three and shared the best, or made one. Sharing only the best was no better than making one. *Against it:* 239 clicks in all; the ratings did not go with the clicks (2011) [2].
- **Side by side before feedback.** [M] 33 novices: 445 clicks per million against 398 for those who worked one after another, and more varied work (2010) [3]. *Against it:* small; advertisements.
- **Near and far inspiration.** [M] 707 ideas in 12 public design challenges. Ideas that named their sources were chosen more often, and near sources did better than far ones. The authors are sure that the effect of distance is not positive, and unsure of its size. *Against it:* observational; "good" means shortlisted by experts; only sources that were named (2014) [4]. Other studies of analogy found gains from far sources [S].
- **Choosing.** People tend to choose the feasible idea over the original one, and being told to look for creative ones helped (Rietzschel and others, 2010 and 2014) [S]. *A page of good sketches can still end in the safe pick.*

### How a model fails as a Sketcher

**It draws the same thing.**
- [M] Fifteen current models, among them Claude Opus 5.5 and Fable 5.1, each made screens for pairs of briefs with one goal in two fields. Difference within a model's pair: 0.581, for human designs 0.902. Different models were also more like each other (0.592) than like people (0.764). Nearly every design met its brief: over 90%. *Against it:* made by a company that sells in this field; no model was asked for variety; people had worked from libraries of examples (2026) [5].
- [V] In Google's own tool, five runs of one prompt gave the same one theme of three possible, every time [6].
- [M] 99 people against 99 runs of GPT-4o, ten ideas each: within one run the model stuck to its ideas as much as a person did, and across runs it was far more alike, already in the first idea (2026, but a 2024 model) [7].

**It sticks to what it began with.** In the same study, giving each run a different person's idea to start from had no meaningful effect: the runs drifted back [7]. *This matters where a sketch is given only another first idea and not another direction.*

**It describes what it did not draw.** [M] 120 screens by five tools: about 25% of the stated design reasons were not carried out, 34% for how the thing works (abstract, 2026) [8].

**It pulls the person along.** [M] 60 people who had seen an example: those helped by an image generator stuck more to the example and had fewer, less varied and less original ideas (2024) [9]. *An owner who works the idea out in talk with a model may narrow too. That is my inference.*

### What lessened it

| What | Effect | Conditions |
|---|---|---|
| One planning step that names broad directions, then one idea from each, unseen by the rest | Spread up 0.17 (GPT-5.4), 0.25 (Claude Sonnet 4.6), 0.13 (Gemini 2.5 Pro); best for the last two, level with the best for the first; quality held or rose [10] | [M] 12 short prompts, 150 outputs a cell, quality judged by machine |
| Only saying "stand out from what others would answer" | Smaller gain (0.04 to 0.06), almost free [10] | [M] The same |
| Showing earlier ideas and asking to move away from them | Nearly as wide as the planning step, at higher cost [10] | [M] The same |
| Ordinary people as starting points, plus reasoning in steps | Wider than the people by 26%. Famous innovators as personas did less. Personas alone raised sticking within a run [7] | [M] GPT-4o, fitness products, spread only; quality was not judged |
| List many short ideas, then make them bolder and more different, then write out | Widest of 35 prompts, near a group of people (similarity 0.255 against 0.243) [11] | [M] GPT-4, one product task. In about 15% of runs the model skipped the second step |
| Choosing a design direction before any code is written | Themes covered 1.00 to about 2.9 of 3; more thumbs up for each thumbs down, 3.8 to 5.7 [6] | [V] 309,870 live tasks |
| Naming the exact looks to avoid | Naming the patterns works; a general wish for a less generic look "mostly swaps one default for another" [12] | [V] No figures |

### What did not help, or made it worse

- Turning up the randomness: little gain, then nonsense [7]; at the highest setting the gain in quality reversed [6].
- The named methods of human creativity: prompts built on SCAMPER or C-K theory did not reliably raise novelty. Plain words such as "wild" or "unconventional" did better (five models, 2026) [13]. *"A rule turned round" is close to such a method. It was not tested by itself.*
- Better prompts did not end the likeness *between* models [13].

**A correction to the first pass.** It says that personas changed little. That rests on [11] (GPT-4). The newer [7] found that ordinary personas helped much, and famous ones less.

## The file, line by line

Line numbers are those of `sketcher.md`.

| Line | What it says | Evidence |
|---|---|---|
| 11 | Shows what could be, cheap, to be thrown away | **Bears out** showing several early [2][3]. "Cheap" see line 26 |
| 17 | Works the idea out in talk with the owner | **Mixed.** Nothing on this directly; working with a generator narrowed people [9] |
| 19 | What was turned down, or held impossible, is told only after the first page | **Split.** For: people keep to examples even when told not to [S]; naming a forbidden word can prime a small model (7 billion parameters, single words) [14]. Against: current models moved well away from ideas they saw [10], and naming what to avoid works better than hinting [12]. The cost of drawing a dead idea again was not measured anywhere |
| 19 | The knowledge names no turned-down idea | Same as above |
| 21 | A subagent sees no other sketch | **Bears out only with** its other half, the given starting point [6][7][10] |
| 21 | Handed back without a pick | Weakly: models judge ideas near chance [15] |
| 25 | Goes wide first; differ in kind | **Bears out** the need, strongly [5][6][7] |
| 25 | One takes the owner's own idea further | Nothing found for or against. An idea shown to all sketches would pull them |
| 25 | Another user as starting point | **Bears out** [7] |
| 25 | A rule turned round | Nothing direct; a relative did poorly [13] |
| 25 | A field far from this one | **Speaks against**, for people [4] |
| 25 | Some reach past what can be built today | Weakly for: asking for the unusual raises novelty [13] |
| 25 | The page says how they were kept apart | A stated reason may not match the sketch [8]. That they *were* kept apart does not show that they *are* apart [6][7] |
| 26 | Shows, does not argue | **Bears out** [8] |
| 26 | The cheapest form | **Speaks partly against**: 24 professionals of one company rated polished screens as fitting their stage better and as clearer to others, though they saw worth in rough ones [16]. *Against that:* two different tools were compared; what people like is not what leads to better work |
| 26 | At the size and place of its use | Nothing found |
| 27 | Names the cost, drops no idea for it | **Leans for**: people pick feasible over original [S], so a cost beside each may feed that pull. Not tested |
| 28 | Says what is meant and what is filling | **Bears out** the need [8] |
| 29 | Shows few | More than one, yes [1][2]. How many: nothing found on designs. On goods in shops, too much choice harms mostly when the choice is hard and the wish unclear [S] |
| 29 | Marks its own pick, with a reason | **Unsupported, some against.** Models agreed with experts on ideas 53.3% of the time, where 50 is chance and experts among themselves reached 56.1% [15] (2024 models, research ideas). What the mark does to the owner: nothing found |
| 29 | What the sketches share and what none shows | Nothing found; it is the only line that looks for sameness |
| 30 | Ends at the pick; later ideas go to a list | Nothing found. People found that comparing helps also later than the first stage [1] |
| 34-35 | Sketches apart from the work, marked | Nothing found |
| 36-37 | Neither tests nor builds; writes no task | Nothing found |
| 38 | No reviewer reads a sketch; the owner judges | **Leans for** [15] |
| 39 | "Not tried", never "failed" | Nothing found |
| 47 | Judged on what the owner had not thought of, and on late changes | Nothing found that used either. See below |
| 47 | The share of sketches taken is not counted | Nothing found. That chosen ideas lean safe [S] fits the reason given |

## How one can see that a Sketcher does well

- **Are they different?** Put the sketches side by side without their words, and have someone who did not make them sort them into kinds. [3] and [5] measured difference by judging pairs. One kind among five sketches is the common fault.
- **Is what the page says in the sketch?** Take each stated point and look for it [8].
- **Did the owner criticise, compare or mix?** Only praise is what one design alone gets [1].
- **Weak signs:** that each sketch meets the brief, which models nearly always manage [5]; the model's own ranking [15]; the count of ideas.
- Difference is not worth. None of the studies that widened a model's ideas showed that the thing built became better; most say so themselves [7][10].

## Anything else

- **The strongest known faults meet in the sketch that looks finished.** Models meet the brief, look polished and look alike. An owner shown three such pages may see three choices where there is one.
- **The planning step is where the Sketcher earns its worth**, by [6] and [10] alike. In the file it is half a sentence, and nobody checks the starting points before the drawing begins.
- **Another model is not another mind**: different models came back nearly as alike as one model's own [5].
- **The gain in [2] came from the talk over several designs**, not from having made them. For a role that works while the owner is away, that part may be lost.

## Not found, not checked

- None was found by these searches: a sketching role for agents; the effect of a marked pick; how many designs to show; a trial of holding back rejected ideas; sketches for text, film or a way of working.
- Whether spread carries over from slogans and product ideas to screens is assumed. [6] is the nearest, and is the vendor's.
- Three pages on examples and on choosing could not be opened (two refused, one was down), so that evidence is [S] only.
- [7], [8], [10], [13] and [16] are recent and I saw no repeat of them by others.
- Buxton's book was not read. "Cheap and thrown away" is his view as commonly told [O].

## Sources

1. Tohidi, Buxton, Baecker, Sellen, Getting the right design and the design right, 2006. https://groups.cs.umass.edu/nmahyar/wp-content/uploads/sites/8/2019/01/reading22.pdf
2. Dow and others, Prototyping dynamics, 2011. https://d.ucsd.edu/srk/papers/2011/PrototypingDynamics-CHI2011.pdf
3. Dow and others, Parallel prototyping, 2010. https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-submitted.pdf
4. Chan, Dow, Schunn, Do the best design ideas (really) come from distant sources, 2014. https://joelchan.github.io/files/2014-desstudies-nearfar-manuscript.pdf
5. Design Creativity Bench, 2026. https://arxiv.org/html/2610.11539
6. Google Labs, Stitch: creative exploration, 2026. https://labs.google/code/experiments/stitch-creative-exploration [V]
7. Deng, Brucks, Toubia, Barriers to diversity in LLM ideas, 2026. https://arxiv.org/html/2602.20408v1
8. Design Theater, 2026. https://arxiv.org/html/2607.22928
9. Wadinambiarachchi and others, Generative AI and design fixation, 2024. https://arxiv.org/html/2403.11164v1
10. Ibrahim and others, Anchorless diversification, 2026. https://arxiv.org/html/2605.30150
11. Meincke, Mollick, Terwiesch, Prompting diverse ideas, 2024. https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2024/02/for-web-AI-idea-variance.pdf
12. Anthropic, Prompting Claude Opus 5.5. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 [V]
13. Carichon and others, IDEAFix, 2026. https://arxiv.org/html/2606.00875
14. Semantic gravity wells, 2026. https://arxiv.org/html/2601.08070v1 (abstract and the section on the model)
15. Si and others, Can LLMs generate novel research ideas, 2024. https://arxiv.org/html/2409.04109v1
16. Rethinking the UI of GenUI, 2026. https://arxiv.org/html/2606.13843 (abstract; its figures were not found by my search of the page)

Seen in summaries only: Rietzschel, Nijstad, Stroebe on choosing ideas; Smith, Ward, Schumacher 1993 on keeping to examples; Chernev and others 2015 on too much choice; studies of far analogies.

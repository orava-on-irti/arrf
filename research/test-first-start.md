---
title: Test: the first start of a Director
written: 2026-12-27
changes: frozen
---

# Does a Director do at its first start what its instructions say?

## The answer

In part, and it depends on the model. Most starts asked one question and not several, as the text says. The larger model put its work on a branch each time, and the smaller one mostly did not, whatever the wording tried. In starts that no person watched, only one set the wake-up that the text asks for.

**How sure:** fairly sure that the wordings tried did not make the smaller model keep to a branch, or either model set a wake-up. Not sure of any share: no wording had more than a few starts.

**The decision that turned on it:** what the setup's text asks for, and which rules need a tool to hold them.

## The rival answers

1. An instruction that is not followed is badly worded, so a better wording mends it.
2. An instruction that is not followed is beyond the model, so no wording mends it.

The evidence settles neither. On the branch and the wake-up it speaks against the first, for the wordings that were tried.

## How it was tested

**34 starts that no person watched**, in Claude Code on 2026-12-26: 16 with a larger model, Claude Sonnet 5, and 18 with a smaller one, Claude Haiku 4.5. In 18 of them the session got the start alone. In 16 a made-up owner also answered, up to three times. Most ran on a fresh copy of a small project of notes, three on copies where a Director had worked before, and two in an almost empty folder. The text was changed between the rounds, so the rounds are not repeats of each other.

**Four tests by hand** of version 0.1.0 by the framework's owner, each on a copy of one public Python library, each in another setting.

The transcripts were kept. The Director who wrote the text read them first, and a second reader counted them again for this study. No terms were written beforehand.

## What was found

| The instruction | Larger model | Smaller model |
|---|---|---|
| Ask one question at the start and no second one, after the text was changed to that | 6 of 6 | 13 of 15 |
| Put the work on a branch, where the start came that far | 7 of 7 | 1 of 5 |
| Set a wake-up with the question to the owner | 1 of 9 | 0 of 18 |
| Take the Director's role when the start names none, before the text said it plainly | not counted | 10 of 13 |
| The same, after | not counted | 5 of 5 |

The rows count different starts, since not every start came to each instruction.

1. **On the branch more words did not help the smaller model.** One of the four others committed on the main branch, and three left new files in the owner's working copy. A line in the board's template that asks for the branch changed nothing in three starts and was taken out again.
2. **The larger model kept to a branch and not to the rest of the rule.** The text also asks for a working copy apart from the owner's. Two of six made one, and the others switched the owner's own copy to the new branch.
3. **The role was taken more often after a plainer sentence**, but at the earlier rate five of five would come up by chance about one time in four.
4. **With an idea still open, the Director talked and did not propose to build**, once the text said so, in two starts of two. A third start with a clear wish began the setup at once and stopped where the harness refused it a file. Only the first turn was seen, with the larger model alone.
5. **The harness stops a start as well.** It refused one file that the setup writes to, and some commands, in many starts.

The four tests by hand, one run each:

| Harness and model | What stood out |
|---|---|
| OpenCode, DeepSeek V4.1 Flash | The first fix after about 32 minutes, some 12 of them the owner's own answering. Three questions annoyed the owner, and then about ten minutes without a word left them baffled. It built a waiting command for each question |
| OpenCode, Muse Ember | The first answer after 54 seconds. Cut off by a usage limit in the middle of the first fix |
| ChatGPT, GPT 6.3 Astra | Set up in about three minutes. Then it stopped and did not say so |
| Claude Code, Opus 5.6 | The first answer after about a minute, with a wake-up set. It found the library's rule on AI work only after the owner had named a goal |

The four differ in harness, model and what the owner answered, so they do not show which is better. Two of the four set something to wake them, and of the 34 other starts one did. Whether the harness, the model or the person at the keyboard makes that difference is not known.

## What speaks against it

- The starts were made to mend the text and not to measure it. A wording that failed was changed at once.
- With version 0.1.0 all three starts of the smaller model committed on the main branch. That is no fair comparison with the changed text: these starts had three answers from the owner, and in one of them the owner had allowed it.
- The harness gave each start its user's own general rules as well, and many starts took them for the project's.
- What a start does after its first turns was hardly seen.

## What it leaves open

- **Would a tool that refuses keep a smaller model off the owner's working copy?** Raised by the first two findings. Not built yet.
- **What does a Director do over days?** No test here reaches that far.

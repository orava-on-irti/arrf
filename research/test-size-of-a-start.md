---
title: Test: making the files shorter
written: 2026-12-27
changes: frozen
---

# Does a shorter text make a role's start cheaper, and does it lose anything?

"A start" is what a session reads of the framework's files before it works in a role.

## The answer

Shorter wording hardly makes a start cheaper: it saved about 20 to 120 tokens of 5,900 to 13,000. Moving text that a role does not need into another file saved about 800 for each role but the Director. Cutting did lose things: an earlier cut took seven lines that readers then missed, and they were put back. At the release of 0.1.0 a start still cost more than before the work began, for every role but one, since new rules and plainer words had been added meanwhile.

**How sure:** sure of the counts, as estimates by one tool. Not sure that the last shortening lost nothing: one reader a version, all of one model.

**The decision that turned on it:** whether to go on shortening sentences or to move text instead.

## The rival answers

1. The files are wordy, so shorter wording saves much.
2. The files are full, so only moving or dropping a rule saves much.

The evidence bears out the second.

## How it was tested

A tool counts the framework's files that a role reads at its start, on empty templates, at 2.3 characters to a token.

1. **First the comments in the templates were cut.** Two sessions that had not seen the reasoning then used the files.
2. **Then the wording of the role files was shortened**, with the two pages that go with them. For each role one fresh reader answered questions from the old text and another the same questions from the new, eight for a role and fourteen for the Director, twelve readers in all.
3. **Then a part that only the Director needs was moved into a file of its own.**

## What was found

1. **The cut of the comments went too far.** The two sessions missed seven of the cut lines, and three of one session's guesses came from the cut. The lines were put back, and little of the saving was left.
2. **The shorter wording saved 20 to 120 tokens at a start**, and 150 to 230 with a task. One reader missed a clause, which was put back. Otherwise no answer changed its meaning.
3. **A first saving was not real.** The Director's part had been moved to the end of a file, and the count left it out for the other roles. A fresh session then read the whole file in one go. Only the move into a file of its own saved about 800 tokens for each of the other roles.
4. **The start grew all the same:**

| Role | Before the work | At 0.1.0 |
|---|---|---|
| Director | 12,600 | 15,900 |
| Maker | 5,700 | 6,800 |
| Researcher | 5,900 | 7,400 |
| Reviewer | 8,000 | 7,000 |
| Auditor | 6,100 | 7,100 |
| Sketcher | 6,000 | 7,000 |

## What speaks against it

- The tokens are estimated from characters. A model's own count differs.
- The questions show what a reader can say about the rules, and not what a session does with them in long work.
- The count leaves out what a project writes into the files, and that comes on top.

## What it leaves open

- **What does a start really need?** Several projects that use the framework, and one tested model, say that it reads too much.
- **Does a role that reads less work worse?** That needs a measure of the work, which the framework does not have yet.

---
title: The maker, work on code
status: first draft, 2026-12-24
changes: live
---

# The maker: work on code

This file is read with the task where the thing to make is code.

1. **A session works on a branch of its own.** Beside other sessions it works in a working copy of its own, and it never moves the branch of a checkout that another session works in.
2. **It shows a reported fault before it mends it**, by a test that fails on the old code.
3. **It takes the main line into its branch before it ticks.** It ticks a point with the project's checks passing at the commit that the evidence names. The ticks are a later commit.
4. **Its evidence holds for that commit.** Where the main line moved since, the maker takes it in again and runs the checks again before the commit that closes the task, which is the last of the work.
5. **A test of the behaviour that the task changes is changed with it**, and the hand-back names each such test. No other test or guard is weakened or removed.
6. **Tested code may be changed.** The earlier commit keeps the code that an old result was measured on, and is never rewritten.

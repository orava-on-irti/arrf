---
title: The maker, work on code
status: stands
changes: live
---

# The maker: work on code

This file is read with the task where the thing to make is code.

1. **A session works on a branch of its own.** Beside other sessions it works in a working copy of its own, and it never moves the branch of a checkout that another session works in.
2. **The maker shows a reported fault before mending it**, by a test that fails on the old code, or by something else that another session can run again.
3. **The maker takes the main line into its branch before it ticks.** The maker ticks a point only when the project's checks pass at the commit that the evidence names. The ticks are a later commit.
4. **The evidence holds for that commit.** Where the main line moved since, the maker takes it in again and runs the checks again before the commit that closes the task, which is the last of the work.
5. **A test of the behaviour that the task changes is changed with it**, and the hand-back names each such test. No other test, check or safeguard is weakened or removed.
6. **Tested code may still be changed**, in a new commit. The earlier commit keeps the code that an old result was measured on, and is never rewritten.

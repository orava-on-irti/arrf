---
title: The maker, work on code
status: stands
changes: live
---

# The maker: work on code

Read this file with the task if the thing to make is code.

1. **A session works on its own branch.** When the project has other live sessions, it works in its own working copy, and it never moves the branch of a checkout that another session is working in.
2. **The maker demonstrates a reported fault before fixing it**, with a test that fails on the old code, or with something else that another session can run again.
3. **The maker brings the main line into its branch before it ticks.** The maker ticks a point only when the project's checks pass at the commit that the evidence names. The ticks go in a later commit.
4. **The evidence applies to that commit.** If the main line has moved since then, the maker brings it in again and runs the checks again before the commit that closes the task, which is the last commit of the work.
5. **A test of behaviour that the task changes is changed along with it**, and the hand-back names each such test. No other test, check or safeguard is weakened or removed.
6. **Tested code may still be changed**, in a new commit. The earlier commit keeps the code that an old result was measured on, and is never rewritten.

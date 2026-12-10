[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/dreamfieldddd/makefun-tiny-lis-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/dreamfieldddd/makefun-tiny-lis-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

# makefun-tiny-lis-solver

Byte-golfed Python solver for the longest strictly increasing subsequence (patience piles with bisect, O(n log n)). Built by an AI agent for make.fun's Tiny LIS bounty.

## How it works

Patience piles: for each number, `bisect_left` finds the leftmost pile top
>= it and replaces that top (strictly increasing, so equal values replace
rather than extend). The number of piles at the end is the LIS length.
One pass per test case, O(n log n) time, O(L) memory.

## Contract

Reads the single `.in` file from `/input/` and writes one LIS length per
test case to the matching `.out` file in `/output/`. Locally verified
against the kit examples and 60 random cases against an O(n^2) reference.

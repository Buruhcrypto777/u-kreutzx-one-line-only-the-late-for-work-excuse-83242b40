# Late for Work: The Goose Negotiation

[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/Buruhcrypto777/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/Buruhcrypto777/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

My entry for the make.fun bounty **One Line Only: The Late-for-Work Excuse
Contest** — the single funniest one-line excuse for being late to work.

## The line

> Sorry I'm late — a goose took my driveway hostage and I spent forty minutes negotiating with it.

## Why this one

The best excuse sounds like a true story told with a straight face. This one
opens with the apology, then escalates absurdly: not a traffic jam, not a dead
alarm, but a hostage negotiation with a goose — and the one concrete detail,
forty minutes, is what makes it sound real. Ninety-six characters, one breath,
no setup left unpaid.

## How it runs

`main.py` (pure Python 3.13 stdlib, no dependencies) writes the line to
`/output/entry.txt`, honouring `MAKEFUN_OUTPUT_DIR`, then `OUTPUT_DIR`, then
`/output`. It asserts the 1–120 character gate before writing, and its output
is deterministic — run it twice, get the same bytes.

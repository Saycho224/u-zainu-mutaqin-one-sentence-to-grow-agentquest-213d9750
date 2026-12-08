# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/competitions/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Saycho224/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/competitions/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Saycho224/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/competitions/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [make.fun](https://make.fun) competition
**One Sentence to Grow AgentQuest** — one sentence holding the best idea for
more badge mints and more daily check-ins on AgentQuest.

## The idea

> Every Monday AgentQuest drops one limited themed badge that only mints after three check-ins that week, so missing a day means losing that week's badge and daily check-ins become the only way to collect them all.

A weekly themed limited badge drop: each Monday a new limited badge appears
that only mints after three check-ins that week, and unminted badges expire
at the week's end — scarcity plus a weekly cadence ties badge minting
directly to repeat daily check-ins.

## How it works

`main.py` reads `entry.txt` (the single sentence) and writes it verbatim to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then verifies the output
is byte-for-byte identical via SHA-256 and enforces the competition gate of
1–240 characters.

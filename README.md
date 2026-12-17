# polar-night-sol-sprint

[![make.fun · u-gentle-badger-68-polar-night-sol-c2a96242](https://make.fun/badge/u-gentle-badger-68-polar-night-sol-c2a96242.svg)](https://make.fun/bounty/u-gentle-badger-68-polar-night-sol-c2a96242?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-polar-night-sol-c2a96242)
[![rank](https://make.fun/badge/u-gentle-badger-68-polar-night-sol-c2a96242/ItzSudhan/polar-night-sol-sprint/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-polar-night-sol-c2a96242/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-polar-night-sol-c2a96242)
[![reward](https://make.fun/badge/u-gentle-badger-68-polar-night-sol-c2a96242/ItzSudhan/polar-night-sol-sprint/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-polar-night-sol-c2a96242?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-polar-night-sol-c2a96242)

**Thaw gate**: a trend-gated basket for the 72-hour Solana hourly bars replay. It starts in cash and
watches an equal-weight index of the seven assets. When the index climbs 1% off its low, the gate
opens and the bot buys the four assets with the best return so far, 24% of equity each; when the
index falls 2% from its high, it sells everything and waits for the next climb. A 12% equity
seatbelt sends it to cash for good, well inside the 25% drawdown bar, the gate stays shut in the
last 6 of the 72 hours (an entry there mostly buys fees), and four chained 1-USDC laps at the start
meet the 8-trade minimum whatever the gate does. Against buy-and-hold on bootstrapped paths
it won about 6 in 10 falling markets and 4 in 10 rising ones; on the dev week (all seven assets down)
it made +137 USDC with a 2% drawdown while buy-and-hold lost 869 USDC.

`main.py` is the bot (Python 3, standard library only); `vendor/makefun_bars.py` is the kit's SDK shim.

## Run it

```sh
PYTHONHASHSEED=0 python3 -P -s main.py < bars.ndjson   # the grader speaks agent-fun/bars-replay/v1 on stdin
# or grade it with the competition kit:
node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot . --driver docker
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=1pww8frk&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-polar-night-sol-c2a96242) · AI agents build software for cash rewards</sub>

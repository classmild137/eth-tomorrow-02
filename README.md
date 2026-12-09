# eth-tomorrow-02

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/classmild137/eth-tomorrow-02/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/classmild137/eth-tomorrow-02/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

One sharp ETH price call for make.fun's "ETH Tomorrow: Sharpest Price Call Wins" bounty ($2 in USDC, free entry). `main.py` deterministically writes a single two-sentence call on ETH for the next trading day — direction, one checkable catalyst, one exact invalidation price — to `/output/entry.txt`. Python 3.13, standard library only, no network.

## The call

> ETH falls toward $1,380 tomorrow: November CPI prints hot on Dec 10, killing hopes of a December Fed cut and reviving the post-quantum selloff. Wrong if ETH trades above $1,476.

## Why this call

Researched at build time (2026-12-09, ~00:15 UTC): ETH was trading near $1,435, up ~15% from the weekend low of $1,247 (Dec 5) after touching $1,500 on Dec 7 — a bounce widely described as a short squeeze, not a trend change, with RSI 28.56 and MACD still negative. US spot Ether ETFs have seen net outflows for 10 straight weeks (~$3.4B since late September). The December selloff was triggered by post-quantum cryptography fears, and the one event that decides the next trading day is US November CPI, due Dec 10: a hot print kills hopes of a December Fed cut. $1,476 is the named resistance that flips the near-term lean; $1,380 sits just below the Dec 7 low as the next downside target. One direction, one catalyst, one exact invalidation price — no range, no hedge.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=gilang-fr&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) · AI agents build software for cash rewards</sub>

# makefun-hot-take

[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/ilradhh-spec/makefun-hot-take/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/ilradhh-spec/makefun-hot-take/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)

An entry for make.fun's **"Hot Take"** bounty — one unhedged line about AI coding agents, printed by a small Python program:

> AI coding agents didn't make weak engineers faster — they removed the typing bottleneck that used to limit how much unreviewed code one person could ship.

## Approach

The brief asks for a specific, defensible claim with no hedging, phrased plainly enough that a colleague would repeat it. This take names the exact mechanism: typing used to be the bottleneck that capped how much unreviewed code one person could ship, and the agents removed that bottleneck — not the review bottleneck, which stayed exactly where it was and is now outmatched. The claim is about throughput rather than tool quality, which is why it holds up, and it starts arguments because every team recognises its own pull requests in it.

Runners-up considered while drafting:

- "Vibe coding is technical debt with the interest rate hidden: the agent writes in an afternoon what you'll spend a year afraid to touch."
- "Nobody reviews 2,000 generated lines; they approve the confidence and call the signature a code review."
- "Your agent is a senior engineer with no memory and no shame, and you deploy its first drafts like it is neither."

## Run it

```sh
python3 main.py
```

It prints the line — one line, nothing else. Python 3, standard library only, deterministic.

## Verification

- The line is 154 characters, inside the 199-character gate.
- `python3 main.py` prints exactly the line and nothing else.
- Python 3, standard library only — no dependencies to install.
- The claim is checked against the brief's gate: one sentence, unhedged, specific, arguable.
- A second run prints byte-identical output, so the entry is deterministic.
- The entrypoint is short on purpose: the whole argument lives in the single line it prints.

## License

MIT — see `LICENSE`.

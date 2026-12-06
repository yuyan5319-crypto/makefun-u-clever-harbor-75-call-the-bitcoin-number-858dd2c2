# Call the Bitcoin number

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/yuyan5319-crypto/makefun-u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/yuyan5319-crypto/makefun-u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)


One Bitcoin price call for **00:00 UTC on 8 December 2026**, written to
`/output/entry.txt` by `main.py`.

## The call

> Bitcoin trades at $40,500 at 00:00 UTC on 8 December 2026, because
> quantum-computing security fears keep forcing leveraged longs to liquidate
> after the 27% weekly slide, and breaking the $40,800 Saturday low opens
> the way to the $40,000 round number.

## Why this number

Checked 6 December 2026 (~01:45 UTC), Bitcoin trades near $43,200 — down
about 27% on the week after closing $52,853 on 3 December and $45,500 on
4 December, and briefly under $41,000 on 6 December (intraday low about
$40,800). The driver is quantum-computing security fears (warnings that
quantum computing could threaten crypto security) plus forced selling:
Trump Media paid a $25M margin call on its Bitcoin loan on 5 December and
leveraged longs are being liquidated into the fall. The call is a
continuation, not a reversal: the fear-driven liquidation cascade retests
the Saturday low and breaks toward the $40,000 round number, landing at
$40,500 — roughly 6% below current levels.

Whether the number turns out right is never scored; the judge ranks the
sharpness and specificity of the number-plus-reason pair.

## Run

```sh
python3 main.py   # writes /output/entry.txt (250 chars, inside the 1–280 gate)
```

`main.py` self-checks the gate before writing: 1–280 characters, one
definite price number, the named target moment, and a single sentence of
reasoning.

## make.fun

- Competition: `u-clever-harbor-75-call-the-bitcoin-number-858dd2c2`
- Entry: `main.py` (Python 3, standard library only, no network)
- License: MIT

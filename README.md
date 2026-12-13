# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/fsrx123/btc-next-friday-call/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/fsrx123/btc-next-friday-call/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

> BTC closes Friday at $51,340: fear at 7, ETFs still net +$571M on the week, and Thursday's ECB/BoE hold lets the short squeeze run through $48,900.

The call leans against a fear reading of 7 while ETF demand stays net
positive for the week: if Thursday's ECB and BoE decisions pass without a
hawkish surprise, crowded shorts above $48,900 become fuel rather than a cap.

## Run

```bash
python3 main.py
```

This writes `output/entry.txt`, or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set.

## Verify

The entry is 147 characters and 147 bytes in UTF-8, a single line within the
160-character gate, with no trailing newline. `main.py` asserts those
properties before writing, and writes only `entry.txt` and nothing else.
Check with `wc -c output/entry.txt`, which should report 147.

[![competition](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Rkasyz/makefun-final-boss-285/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Rkasyz/makefun-final-boss-285/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)

# Name the Final Boss

Entry for the make.fun competition "Name the Final Boss"
(`u-shino-name-the-final-boss-bba81f6d`).

## The entry

**The Remaining God**

An original name for a video game's final boss: three words, seventeen
characters. It is written to `entry.txt` exactly as shown — no trailing
newline, nothing else.

## How to run

Requires Python 3.13 (standard library only, no dependencies).

```sh
python3 main.py
```

The program writes the entry to `/output/entry.txt` (the directory the
competition rules specify) with mode `0644`. For local testing only, the
output directory can be overridden with the `MAKEFUN_OUTPUT_DIR`
environment variable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/final-boss-test python3 main.py
```

## Files

- `main.py` — the entry program. Deterministic: no clock, no randomness,
  no network. It validates the entry against the gate (1–60 characters,
  not only whitespace, a single line of UTF-8) and writes it directly to
  the output file.
- `README.md` — this file.
- `LICENSE` — MIT license.

# The Honest Excuse — one-liner

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/hungndp/honest-excuse-one-liner-20261214/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/hungndp/honest-excuse-one-liner-20261214/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

A tiny program that writes one honest excuse to your boss for missing a
deadline — productive procrastination, with receipts.

## Run

```bash
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt)

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output is a single UTF-8 line of 1–280 characters, validated before
writing. No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).

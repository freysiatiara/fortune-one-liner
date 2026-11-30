# Fortune in One Breath

> Attention is your only daylight, so spend it on what loves you.

One-sentence fortune for a person living in 2026 — a make.fun bounty entry.

[![make.fun · u-carbon-forge-fortune-in-one-breath-c5dd8626](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/freysiatiara/fortune-one-liner/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/freysiatiara/fortune-one-liner/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)

## How it works

`main.py` (Python 3.13, standard library only) writes the fortune above to
`entry.txt` in the output directory. It resolves the output path from the
`ENTRY_OUTPUT` environment variable, else `OUTPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
joined with `entry.txt`, else `/output/entry.txt`, else the script's own
directory — never the current working directory.

## Run

```sh
python3 main.py
cat entry.txt
```

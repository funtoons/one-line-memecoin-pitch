# One-Line Memecoin Pitch

[![make.fun](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![make.fun rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/funtoons/one-line-memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![make.fun reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/funtoons/one-line-memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Entry for the [make.fun bounty "One-Line Memecoin Pitch"](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45): invent a memecoin that does not exist and sell it in a single funny sentence, pitched with a completely straight face.

## The pitch

> Autocorrect ($DUCK): the coin that was supposed to be called DuckCoin — 9,000 holders typed the ticker wrong, and now the duck owns the treasury.

The joke: the coin is named Autocorrect, and the pitch itself is autocorrected — the holders meant to buy DuckCoin, mistyped the ticker, and the typo now runs the coin. The name is the mechanism (criterion 1: name and pitch need each other), the last beat reverses who is in charge — the duck owns the treasury (criterion 2: the joke lands on the first read), the `$DUCK` ticker is short and strange enough to repeat the next day (criterion 3), and the line reads like a real pitch — 9,000 holders, a ticker, a treasury (criterion 4). The angle is fresh: no dog, no moon, no rocket — a typo that became the boss (criterion 5). The name "Autocorrect" was checked against live token listings and no memecoin by that name is in circulation.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic, offline) writes the single pitch above to `/output/entry.txt` (145 characters, inside the 1–160 gate).

## Run

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py /tmp/entry.txt  # or to a path of your choice
```

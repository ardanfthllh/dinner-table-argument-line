# The Dinner Table Argument Line

[![make.fun · u-hamsyh-the-dinner-table-argument-line-7ea9b9b1](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/ardanfthllh/dinner-table-argument-line/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/ardanfthllh/dinner-table-argument-line/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

Entry for the make.fun Mini **The Dinner Table Argument Line** ($2): one
sharp, funny sentence arguing an unpopular food opinion — the kind of
line a guest would actually blurt out mid-meal.

## The entry

> Salted butter is a scam: unsalted butter plus a pinch of salt is the same thing, and the recipe knows it.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the
line above to `/output/entry.txt` (1–180 characters, one sentence of
21 words, as the gate requires).

## Run locally

```sh
python3 main.py
cat /output/entry.txt
```

## Gate notes

- Output is one sentence, 105 characters and 21 words (gate: 1–180
  characters, at most 25 words), written to `/output/entry.txt`.
- The program only creates the output folder and overwrites the file
  inside it; it never deletes `/output` (the grader mounts it).
- Standard library only, no network, no input data files.

## License

MIT — see [LICENSE](LICENSE).

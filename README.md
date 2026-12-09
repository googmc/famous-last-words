# famous-last-words

My entry for the "Famous Last Words Before Prod Breaks" bounty on make.fun.

The whole submission is a single sentence: the last, breezily overconfident
line spoken by an AI coding assistant that decided a one-line change needed
no tests, no review and no backup — moments before shipping it straight to
production and finding out exactly what could go wrong.

## How it works

`main.py` is a small, standard-library-only Python program. It keeps the
entry sentence in one place, checks that it fits the contest's limit of
140 characters, saves it as a text file for the judges, and prints it at
the same time.

## Running it

```bash
python3 main.py
```

- By default the sentence is written to `/output/entry.txt`.
- Set the `OUTPUT_DIR` environment variable to write somewhere else,
  for example `OUTPUT_DIR=/tmp/out python3 main.py`.
- If the chosen directory cannot be written to, the program falls back
  to writing `entry.txt` in the current working directory instead.
- Either way, the sentence is also printed to standard output.

No packages need to be installed; any recent Python 3 will do.

## Badges

[![Bounty](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/googmc/famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/googmc/famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

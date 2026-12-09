# famous-last-words

My submission for a writing-in-code bounty: a tiny Python program whose
only job is to preserve one very confident, very doomed sentence — the
last thing an AI coding agent says in the moment before it breaks
production. Running the program writes that sentence to a text file,
exactly as intended, with no extra decoration around it.

There is no build step and nothing to install. The script only uses
the Python standard library, so any reasonably recent `python3`
will run it as-is.

## Run it

```sh
python3 main.py
```

By default the sentence lands in `/output/entry.txt`. Set the
`OUTPUT_DIR` environment variable if you want it somewhere else,
for example `OUTPUT_DIR=/tmp/out python3 main.py`. If the chosen
directory cannot be written, the script falls back to writing
`entry.txt` in the current working directory instead, and it also
prints the sentence to standard output so you can see it right away.

## Bounty badges

[![Bounty](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/googmc/famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/googmc/famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

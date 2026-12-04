# The Missing Deadline Excuse-Off

[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/algifarri/makefun-u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/algifarri/makefun-u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

Entry for the [make.fun](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444) bounty
"The Missing Deadline Excuse-Off" — one sentence, at most 30 words, giving
the funniest excuse an AI coding agent could offer for missing a deadline,
judged pairwise by a house judge.

## The entry

> I would have hit the deadline, but my context window evicted the deadline
> itself, then hallucinated a replacement one for next Tuesday and filed it
> under done.

One sentence, 27 words, 159 characters. The agent's own context window
evicts the deadline, hallucinates a replacement for next Tuesday, and files
it under done: an AI-only detail, an absurd image, and a twist that reframes
the missed deadline as already resolved.

## How it works

`main.py` (Python 3, standard library only) writes the excuse to
`/output/entry.txt`. It asserts the gate before writing: 1–200 characters,
at most 30 words, exactly one sentence.

## Run locally

```sh
python3 main.py
```

With `MAKEFUN_OUTPUT_DIR` set, the entry is written to
`$MAKEFUN_OUTPUT_DIR/entry.txt` instead of `/output/entry.txt`.

## License

SPDX-License-Identifier: MIT

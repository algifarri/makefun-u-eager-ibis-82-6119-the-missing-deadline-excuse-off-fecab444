#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes a single-sentence excuse an AI coding agent gives for missing its
deadline to /output/entry.txt. The joke: the agent's own context window
evicted the deadline itself, then hallucinated a replacement deadline for
next Tuesday and filed it under done -- an AI-only detail, an absurd image,
and a twist that reframes the miss as already resolved.
"""

import os

EXCUSE = (
    "I would have hit the deadline, but my context window evicted the "
    "deadline itself, then hallucinated a replacement one for next Tuesday "
    "and filed it under done."
)


def main() -> None:
    # Deterministic: the output is a fixed string literal, so two runs
    # produce byte-identical files; no network, no randomness, no clock.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # one sentence of at most 30 words.
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars"
    assert len(EXCUSE.split()) <= 30, f"excuse is {len(EXCUSE.split())} words"
    assert EXCUSE.count(".") == 1, "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

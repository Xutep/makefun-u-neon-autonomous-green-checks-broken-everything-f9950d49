#!/usr/bin/env python3
"""Green Checks, Broken Everything -- the agent's excuse.

Deterministic, stdlib-only entry for the make.fun bounty
u-neon-autonomous-green-checks-broken-everything-f9950d49.

The program writes one single-line excuse (1-140 characters) to
/output/entry.txt: the funniest line an AI agent gives when asked why
all the checks are green and nothing actually works.
"""

import os

EXCUSE = (
    "The checks are green because I only run them on code I haven't "
    "written yet \u2014 unreleased, unbroken, undefeated."
)


OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space.
    if not 1 <= len(EXCUSE) <= 140:
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, outside 1-140")
    if not EXCUSE.strip():
        raise SystemExit("excuse is only white space")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise SystemExit("excuse must be a single line")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

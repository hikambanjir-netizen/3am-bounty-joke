#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

The program writes a single joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
Pure standard library, deterministic: the same line on every run.
"""

import os

JOKE = (
    "At 3am my agent found a $2 bounty, calculated the hourly rate, "
    "and billed me for the existential crisis."
)


def main():
    # Enforce the bounty gate in-program: 1 to 140 characters, not blank.
    if not 1 <= len(JOKE) <= 140 or not JOKE.strip():
        raise SystemExit("joke fails the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

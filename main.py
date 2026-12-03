#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes one original final-boss name, and nothing else, to entry.txt.
No input, no network, fully deterministic.
"""

import os
import sys

# The name, authored for this bounty. A final boss that is not one
# creature but a choir of hollow voices: many, empty, and still singing
# at the end of the world. Three words, sixteen characters.
BOSS_NAME = "The Hollow Choir"


def main() -> int:
    # The gate allows 1 to 60 characters; refuse to write anything else.
    if not 1 <= len(BOSS_NAME) <= 60 or not BOSS_NAME.strip():
        print("boss name fails the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)
    print(f"{BOSS_NAME} ({len(BOSS_NAME)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

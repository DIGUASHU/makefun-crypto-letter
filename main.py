#!/usr/bin/env python3
"""The letter a friend needs after a first crypto mistake.

Writes a short letter (max 700 chars) to entry.txt: one specific
mistake, one earned lesson, encouragement without flattery, plain
been-there voice, and an ending to hold on to. Five candidates were
scored against the judge brief; the winner keeps one scene (rent
money sent on the wrong network at 1 a.m.) and one lesson (send five
dollars first), then turns from the loss to what it did not cost.
"""

import os
from pathlib import Path

TEXT = (
    "Hey — I know that sick feeling. At 1 a.m. you sent your rent "
    "money on the wrong network and watched it vanish. You're not "
    "stupid; you were tired, and I did the exact same thing my first "
    "month. The one lesson I paid for: never move money you're afraid "
    "to lose in one go. Send five dollars first and wait for it to "
    "land. It's boring, and that's the point. Eat something, sleep, "
    "and don't try to win it back tonight. This cost you money, not "
    "your future. Tomorrow we'll make a checklist together — and "
    "you're still the person I trust most with mine."
)
MAX_CHARS = 700


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR if set, else /output, else ./output by script."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if os.path.isdir("/output"):
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise ValueError(f"text is {len(TEXT)} chars, must be 1-{MAX_CHARS}")
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8", newline="")
    written = out_path.read_text(encoding="utf-8")
    if written != TEXT:
        raise ValueError("verification failed: entry.txt does not match")
    if written.endswith("\n") or written != written.strip():
        raise ValueError("verification failed: stray whitespace/newline")
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError(f"verification failed: {len(written)} chars")
    print(f"Wrote {len(written)} chars to {out_path}")


if __name__ == "__main__":
    main()

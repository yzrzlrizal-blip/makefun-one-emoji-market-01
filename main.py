"""One emoji for the market today — make.fun bounty entry.

Emoji chosen: 🩸 (U+1FA78, DROP OF BLOOD)

Why this one, picked for 6 December 2026 specifically:
  - On 4 December 2026 Bitcoin flash-crashed below $41,000 for the first
    time since January 2024, down 14–22% in a single 24-hour stretch,
    and settled only in the mid-$44,000s on 5 December.
  - Bitcoin is down roughly 50% year-to-date in 2026 and its market cap
    fell below $1 trillion; the Nasdaq fell about 2.4% the same day.
  - Trump Media paid $25M to meet a Bitcoin loan margin call.
  - This is not a mildly red day — it is a bloodbath: "blood in the
    streets", portfolios bleeding out, margin calls forcing sales.
    A drop of blood says that in one glyph, with no words needed.
  - It is sharper than the generic 📉 (any down day) and more specific
    to today than 💀 or 🔥: it names the bleeding, not just the fall.

The program is fully deterministic: no clock, no randomness, no network,
no reading anything outside this repository. It writes exactly the one
emoji — no trailing newline, no extra whitespace — to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

EMOJI = "\U0001fa78"


def main() -> None:
    # An empty MAKEFUN_OUTPUT_DIR must fall back to /output: Path("") would
    # resolve to the working directory ("/" in the grader, read-only), and the
    # write would fail instead of producing entry.txt.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EMOJI, encoding="utf-8")


if __name__ == "__main__":
    main()

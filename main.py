"""Entry for Bitcoin Next Friday: One Number, One Reason.

A single Friday close call for BTC, backed by extreme fear, still-positive
weekly ETF flows, and a Thursday central-bank hold clearing the way for a
short squeeze. Running this module writes that call to entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "BTC closes Friday at $51,340: fear at 7, ETFs still net +$571M on the week, "
    "and Thursday's ECB/BoE hold lets the short squeeze run through $48,900."
)


def main() -> None:
    assert ENTRY, "entry must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, over the 160 limit"

    # Honour the runner's output directory; fall back to ./output locally.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the entry text.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (at most 200 characters).
"""

import os

LINE = (
    "By the end of 2027, I expect AI agents will routinely pay each other "
    "in Bitcoin for small tasks \u2014 but Bitcoin will still finish the "
    "year below $250,000."
)


def main() -> None:
    # The line is one sentence: a hedged forecast with two checkable claims
    # (agents paying agents in Bitcoin; BTC closing 2027 under $250,000).
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

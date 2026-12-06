#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact BTC price call plus one sentence of reasoning to entry.txt.
Stdlib only.
"""

import os

ENTRY_TEXT = (
    "$43,180 — the dead-cat bounce off the $41,000 capitulation low stalls "
    "under broken $45,000 support, with Fear & Greed at 9 keeping dip "
    "buyers thin into Monday's close."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} chars to {path}")


if __name__ == "__main__":
    main()

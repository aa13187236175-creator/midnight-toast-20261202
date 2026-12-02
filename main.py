#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest — make.fun entry.

Writes one short toast recipe — one slice of bread and four ordinary
pantry ingredients — to /output/entry.txt. Sweet, salty and a little
heat, ready in under five minutes with no special equipment.
"""

import os

LINE = (
    "Midnight Honey-Chilli Toast: toast one thick slice of sourdough "
    "until golden. Spread it thick with peanut butter, drizzle with "
    "honey, then scatter a pinch of chilli flakes and a pinch of flaky "
    "salt. The salt wakes the honey, the chilli wakes you up. Eat it "
    "standing at the counter, straight off the board, in under five "
    "minutes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

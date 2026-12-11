#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to /output/entry.txt:
three ordinary ingredients plus the one trick that makes the dish
taste like it came from an expensive restaurant.
"""

import os
import sys

# The recipe: spaghetti + butter + sage.
# The trick: brown the butter until nutty and crisp the sage in it.
RECIPE = (
    "Toss al dente spaghetti in butter browned until nutty with sage "
    "leaves crisped in it \u2014 glossy, golden, tastes like an $18 "
    "restaurant pasta."
)


def main() -> int:
    text = RECIPE.strip()
    if not (1 <= len(text) <= 160):
        print(f"entry must be 1-160 characters, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The grader mounts /output already; creating it when missing only
    # matters for a local run. Never chmod the directory itself.
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Only ever chmod the file we created, never the output directory.
    os.chmod(out_path, 0o644)
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""One-star review of the Moon (make.fun: The Moon Gets One Star).

Writes the entry line to output/entry.txt. Python 3 stdlib only.
Deterministic: identical bytes on every run.
"""

import os

ENTRY = "★☆☆☆☆ Rude. Shone straight through my curtains at 2 a.m., woke the dog, and left before sunrise. One star."

# Hard contest limit: the review must be at most 120 characters.
assert len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, over the 120-char limit"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

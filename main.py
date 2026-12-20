#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You entry.

Writes the dog's text to entry.txt in the output directory.
"""

import os

# Panicked lowercase texts: crime scene, frame-up, and an alibi that
# confesses to a second crime. 133 characters, inside the 160 cap.
LINE = "come home. the cat knocked your blue mug off the counter and is framing me. my alibi is airtight: i was asleep on your clean laundry."


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if not out_dir:
        out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

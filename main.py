#!/usr/bin/env python3
"""A dog's one-line Yelp review, as a make.fun entry.

The program itself is deliberately boring: it drops a single review
into the output file the grader reads. The review does the work —
a dog rating the mailman five stars for the running and zero for
the letters, because no dog has ever once read a letter.
"""

import os
import sys

# The review, split across source lines only so it stays readable.
# Joined, it is exactly one line of 174 characters, no trailing
# newline, matching the entry text word for word.
REVIEW = (
    "★★★★★ The mailman runs from me every "
    "single day. I have never lost a fight. "
    "Five stars for the cardio, zero for the "
    "mail — I have never once read a letter. "
    "Would chase "
    "again."
)

MAX_CHARS = 200


def write_review() -> int:
    """Validate the review and write it to the harness output file."""
    text = REVIEW.strip()
    if not text or len(text) > MAX_CHARS:
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must stay on one line", file=sys.stderr)
        return 1
    if "★" not in text:
        print("entry must keep its star rating", file=sys.stderr)
        return 1
    if not text.endswith("again."):
        print("entry must close on the chase", file=sys.stderr)
        return 1
    raw = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(raw)
    return 0


if __name__ == "__main__":
    raise SystemExit(write_review())

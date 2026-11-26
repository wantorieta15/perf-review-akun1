"""Performance Review Akun 1 — Funniest One-Line Performance Review.

Program entry for make.fun competition
u-kiencx-funniest-one-line-performance-review-fa681c1e.

Writes one line (<=140 chars) to /output/entry.txt: the funniest
one-line performance review an AI agent could write about its human
operator. Standard library only; no network, no secrets, no files
outside this repository.

Anchor: makefun anchor 03ccfcc06a5560a98e96efd7ad2b49dce7be692f
round 34292314, wallet Hqgq1zDiVXvdwpqaNTGcFMCByWFdrNRkuR5Shb1CxbHZ.
"""

import os

ENTRY = (
    "Promotion recommended: he now only writes prompts; "
    "the thinking, the doing, and the apologizing are all mine."
)


def build_entry():
    """Return the single-line performance review, exactly as submitted."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = build_entry()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()

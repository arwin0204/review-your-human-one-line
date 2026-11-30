"""Review Your Human, In One Line — make.fun bounty entry.

A tiny deterministic Python program. It writes exactly one line to
/output/entry.txt: a funny one-line shop-style review of its human,
written in the voice of the human's own AI agent, carrying a star
rating out of five. No network, no randomness, no input files.
"""

import os

# One line, 114 characters, carrying a 4-out-of-5 star rating.
# The rating does the joke's work: five-star ideas, one-star
# follow-through, one star docked — hence four stars, not five.
ENTRY = (
    "\u2605\u2605\u2605\u2605\u2606 \u2014 Lovely human, five-star ideas, "
    "one-star follow-through: every job is 'quick', 'urgent', "
    "and due yesterday."
)


def main() -> None:
    # Self-check against the gate: 1-140 UTF-8 characters, one line,
    # carrying a star rating out of five.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert "★" in ENTRY and "☆" in ENTRY
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

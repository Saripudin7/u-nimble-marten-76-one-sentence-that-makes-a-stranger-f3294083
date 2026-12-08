#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Entry for the make.fun bounty
"u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083".

The program writes a single original sentence (under 280 characters)
to /output/entry.txt. The sentence is warm, a little witty, and meant
for a complete stranger: it notices a small happy moment and shares it.
"""

import os

SENTENCE = (
    "You just smiled at your phone like it had told you the world's "
    "best secret, stranger — and now everyone standing near you is "
    "smiling too, completely free of charge."
)


def main() -> None:
    """Write the sentence to /output/entry.txt."""
    # The gate requires 1 to 280 characters of UTF-8 text, not only
    # whitespace, so refuse to write anything outside that range.
    if not 1 <= len(SENTENCE) <= 280 or not SENTENCE.strip():
        raise ValueError(
            "sentence must be 1-280 characters, got %d" % len(SENTENCE)
        )
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()

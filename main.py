"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt for the
make.fun bounty "One sentence that makes a stranger smile".

Standard library only; runs on stock python3.13 with no network.
The sentence is one line, 1-280 characters, valid UTF-8, with no
links and no wallet addresses, per the bounty gate.
"""

import os

SENTENCE = (
    "You left your smile at home this morning, so I brought you a spare "
    "\u2014 no charge, no receipt, and it fits everyone."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(sentence):
    """Check the sentence meets the bounty gate before writing it."""
    if not sentence or not sentence.strip():
        raise ValueError("sentence must not be empty or only whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            "sentence is %d characters, over the %d limit"
            % (len(sentence), MAX_CHARS)
        )
    sentence.encode("utf-8")  # raises if not valid UTF-8 encodable
    return sentence


def main():
    sentence = validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(sentence.encode("utf-8"))


if __name__ == "__main__":
    main()

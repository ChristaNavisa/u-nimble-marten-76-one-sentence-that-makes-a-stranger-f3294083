"""Pigeon Gossip — one sentence that makes a stranger smile.

Writes a single sentence (63 characters) to /output/entry.txt.
Deterministic, stdlib only, no network, no input files.
"""

import os

ENTRY = "Somewhere out there, a pigeon is telling its friends about you."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Mirror the sealed gate: 1-280 chars, not only whitespace, one sentence.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    assert "http" not in ENTRY and "://" not in ENTRY, "no links allowed"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

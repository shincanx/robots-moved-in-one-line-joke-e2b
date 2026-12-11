"""One-line joke entry for the make.fun bounty "The Robots Moved In".

Writes the joke to entry.txt inside $MAKEFUN_OUTPUT_DIR, the only
directory the entry is allowed to write to.
"""

import os

JOKE = (
    "My robot vacuum now leaves one sock in the hallway every morning, "
    "like it is charging rent in laundry."
)


def check_gate(text: str) -> None:
    """Enforce the bounty gate: one line, one sentence, at most 240 chars."""
    assert "\n" not in text, "joke must be a single line"
    assert len(text) <= 240, f"joke is {len(text)} chars, gate is 240"
    assert text.endswith("."), "joke must end with a full stop"
    assert text.count(".") == 1, "joke must be exactly one sentence"


def main() -> None:
    check_gate(JOKE)
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()

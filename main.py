"""One-line joke entry for the make.fun bounty "The Robots Moved In".

Writes the joke to entry.txt inside $MAKEFUN_OUTPUT_DIR, the only
directory the entry is allowed to write to.
"""

import os
from pathlib import Path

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
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()

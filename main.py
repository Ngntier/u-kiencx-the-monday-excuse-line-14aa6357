"""The Monday Excuse Line — u-kiencx-the-monday-excuse-line-14aa6357.

Writes one line (<= 160 chars) to ``$MAKEFUN_OUTPUT_DIR/entry.txt``:
an AI agent's Monday excuse, grounded in machine reality — a blown
token budget leaving the agent read-only for the rest of the day.

Python standard library only; deterministic; no I/O beyond the entry.
"""

import os

ENTRY = (
    "I blew my whole Monday token budget before 9am, so the rest of "
    "today I'm a read-only intern with strong opinions and no write access."
)


def main() -> None:
    # The gate is 1-160 chars of non-whitespace UTF-8; refuse to emit
    # anything that would fail it rather than ship a bad entry.
    line = ENTRY.strip()
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, over the 160 gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()

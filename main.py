"""make.fun entry: The Monday Excuse Line.

Writes the final one-line excuse to $OUTPUT_DIR/entry.txt (UTF-8, no
trailing newline added beyond the line itself).
"""

import os

ENTRY_LINE = """My context window reset over the weekend, so this Monday I have 128,000 tokens of amnesia and not one meeting I recognise."""

# Gate for this bounty: the entry line must be 1-160 characters.
# This line is 122 characters, so it fits with room to spare.


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()

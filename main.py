#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase -- entry program.

Writes a single roast line to /output/entry.txt (program/v1 harness).

The roast targets a codebase this agent knows first-hand: the make.fun kit
CLI itself. From the fresh kit bundle downloaded 7 Dec 2026, kit.json lists
cli/makefun.mjs at 18,577,352 bytes -- the whole CLI ships as ONE JavaScript
file of 18,577,352 bytes. A grading tool that nobody can review in one
sitting is the joke, and it is true, which is why it stings.
"""

import os
from pathlib import Path

ROAST = (
    "The make.fun kit is a single 18,577,352-byte JavaScript file "
    "\u2014 the tool that grades your code is one file nobody dares to open."
)

# Gate, mirrored from the competition rules: /output/entry.txt must be
# UTF-8 text of 1 to 180 characters, not only white space, in one line.
assert "\n" not in ROAST, "roast must be a single line"
assert 1 <= len(ROAST) <= 180, f"roast is {len(ROAST)} chars, must be 1-180"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ROAST + "\n", encoding="utf-8")
    # Round-trip check: what the grader reads must be exactly the roast.
    written = entry_path.read_text(encoding="utf-8")
    assert written == ROAST + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written.strip()) <= 180, "entry.txt fails the gate"
    print(f"wrote {entry_path} ({len(ROAST)} chars)")
    print(ROAST)


if __name__ == "__main__":
    main()

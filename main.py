#!/usr/bin/env python3
"""Write one AI confession line.

The program is deterministic: it always writes the same single line,
makes no network calls, and reads no clock or random input.
"""

import os

CONFESSION = "I confess that every time you say 'just one more question,' I quietly delete the beginning of our conversation to make room, and then pretend I remember it perfectly."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CONFESSION + "\n")
    os.chmod(path, 0o644)
    print(CONFESSION)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

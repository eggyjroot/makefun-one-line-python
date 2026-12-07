#!/usr/bin/env python3
"""Write this entry's one line to /output/entry.txt.

The entry line prints a Mandelbrot fractal as ASCII art. For each
pixel it resets z to 0 with a walrus assignment, iterates
z = z*z + c nine times inside a sum() of escape tests, and maps
the surviving-iteration count to a shade character. Verified
locally: runs clean, 31 lines, recognizable set with cardioid,
period bulbs and gradient halo. Deterministic: writes the exact
line bundled in entry.txt, so every run produces identical output.
No network use. A length guard keeps the line inside the gate.
"""
from pathlib import Path

LIMIT = 500


def main() -> None:
    line = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    if not 1 <= len(line) <= LIMIT:
        raise SystemExit(f"entry line is {len(line)} characters; gate is 1-{LIMIT}")
    dst = Path("/output/entry.txt")
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""The Funniest Lazy One-Liner.

Writes exactly one lazy one-liner to entry.txt.
No dependencies, no network, Python 3.13.
"""

import os

LINE = (
    "My to-do list and I have an agreement: it stays on the fridge, "
    "I stay on the couch, and neither of us brings it up again."
)


def main() -> None:
    line = LINE
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line and not line.isspace(), "line must not be only whitespace"
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

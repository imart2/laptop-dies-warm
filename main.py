"""Write one dying-laptop one-liner to /output/entry.txt."""

import os

LINE = "At 1%, you opened a 10-hour fireplace video. One of us dies warm."


def validate(line: str) -> str:
    """Hold the line to the gate: 1-120 characters, one line, not blank."""
    assert 1 <= len(line) <= 120, "entry must be 1-120 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    assert line.isascii(), "entry must be plain English ASCII"
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

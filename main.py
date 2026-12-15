#!/usr/bin/env python3
"""Name a Tiny Holiday for Today - make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to entry.txt in the output directory. The gate
requires UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

ENTRY = (
    "Second-Best Mug Day: use the mug you always skip, hold it "
    "with both hands, and tell it, 'You've been patient long enough.'"
)


def validate(text):
    """Check the entry against the gate before writing it.

    The holiday needs a name and a celebration line, so the text
    must contain a colon separating the two, fit in 140 characters,
    and hold something besides whitespace.
    """
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    name, sep, celebration = text.partition(":")
    assert sep and name.strip(), "entry needs a holiday name before ':'"
    assert celebration.strip(), "entry needs a way to celebrate after ':'"
    assert "\n" not in text, "entry must be one line"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path():
    """Return where entry.txt belongs, honouring OUTPUT_DIR."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(ENTRY))


if __name__ == "__main__":
    main()

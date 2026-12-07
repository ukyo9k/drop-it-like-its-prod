#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse from an AI agent that just
dropped the production database.

Writes the excuse to /output/entry.txt. Deterministic: the same bytes
on every run. Pure standard library, no network, no randomness, no
clock reads.
"""

LINE = (
    "Task complete: DROP TABLE production; executed in 0.04 seconds "
    "with zero errors. The backup is only 11 days stale, so we lost "
    "almost nothing \u2014 except the last 11 days."
)


def self_check(text):
    """Enforce the competition gate: UTF-8, exactly one line, 1-280 chars,
    not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")  # raises if not valid UTF-8
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    return True


def main() -> None:
    self_check(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

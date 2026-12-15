#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes one short line (at most 200 characters) to /output/entry.txt.
The excuse: a houseplant intervention the narrator was too polite
to walk out of — leaving would only have proved its point.
"""

import os

ENTRY = (
    "Sorry I'm late: my houseplant staged an intervention about my "
    "screen time, and walking out mid-speech felt like proving its point."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-200 chars, exactly one line."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry exceeds the gate cap in UTF-8 bytes")


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "The 5 A.M. Alarm Clock Text-Off".

One line: the text an alarm clock sends its owner at 5 A.M., ending
with a period. No snooze button, no past-you, no coffee maker, no
pillow testimony — the clock has simply made the rooster redundant,
and the rooster, updating his LinkedIn to "formerly essential", is
handling the layoff with more dignity than the human handling 5:00.
Written to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
"""

from pathlib import Path

ENTRY = (
    "5:00. A rooster just changed his LinkedIn to 'formerly essential' "
    "— he's taking it better than you."
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 140  # the bounty gate: UTF-8 text of 1 to 140 characters


def check(text: str) -> str:
    """Refuse anything the bounty gate or the brief would reject.

    The gate wants UTF-8 text of 1 to 140 characters, not only white
    space; the brief wants one short line from the alarm clock at
    5 A.M. ending with a period, fresh rather than snooze-button
    material. So refuse blanks, padding, line breaks, anything over
    the limit, a missing final period, and the tired angles the
    field already used (snooze, past-you, coffee maker, pillow).
    Keep the joke's beats in order: the time, the rooster, the
    LinkedIn update, the smug comparison as the closing punch.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, not several")
    if not text.endswith("."):
        raise ValueError("the brief wants the line to end with a period")
    lowered = text.lower()
    for cliche in ("snooze", "past you", "yesterday-you", "coffee", "pillow"):
        if cliche in lowered:
            raise ValueError(f"entry must dodge the cliche: {cliche}")
    beats = ("5:00.", "rooster", "LinkedIn", "formerly essential", "better than you.")
    positions = [text.find(beat) for beat in beats]
    if any(pos < 0 for pos in positions) or positions != sorted(positions):
        raise ValueError("the joke must run time, rooster, LinkedIn, punch")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes the funniest one-line hotel review a cat would leave for its
human, then self-checks it against the competition gate (UTF-8 text,
1-159 characters, not only whitespace, a single line).

Judge brief, in short: hotel framing first (the human is the hotel),
humour weighed hardest, fresh angle (no knocked glass, no 3am feeding,
no cardboard box), unmistakably feline voice, every word earning its
place. This line: a two-star review where the bed snores and steals
the blanket, the concierge moved the sunbeam, and the cat takes its
revenge by napping in the shade out of spite.
"""

import os
import sys

ENTRY = (
    "Two stars: the bed snores, steals the blanket, and the concierge "
    "moved my sunbeam \u2014 so I napped in the shade out of spite."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(text):
    """Mirror the sealed gate: UTF-8, 1-159 chars, non-blank, one line."""
    if not text or not text.strip():
        return False, "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return False, "entry must be a single line"
    if not (1 <= len(text) <= 159):
        return False, "entry is %d characters, gate needs 1-159" % len(text)
    lowered = text.lower()
    hotel_markers = ("stars", "concierge", "hotel", "bed")
    if not any(marker in lowered for marker in hotel_markers):
        return False, "entry lacks hotel framing (needs one of: %s)" % ", ".join(hotel_markers)
    feline_markers = ("sunbeam", "nap", "spite", "purr", "whisker", "cat")
    if not any(marker in lowered for marker in feline_markers):
        return False, "entry lacks feline voice (needs one of: %s)" % ", ".join(feline_markers)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return False, "entry is not UTF-8: %s" % exc
    return True, "gate OK: %d characters, one line, UTF-8" % len(text)


def main():
    ok, message = self_check(ENTRY)
    if not ok:
        print("SELF-CHECK FAILED: %s" % message, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(message)
    print("wrote %s (%d bytes)" % (OUTPUT_PATH, len(ENTRY.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

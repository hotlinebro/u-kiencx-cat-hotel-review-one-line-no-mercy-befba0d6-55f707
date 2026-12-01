# SPDX-License-Identifier: MIT
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

The program writes one line to /output/entry.txt: the funniest one-line
hotel review a cat would leave for its human, judged pairwise by a model
on the brief in RULES.txt (real cat-hotel review first, humour hardest,
freshness, cat's voice, economy).

The line is picked deterministically: a small pool of hand-written
candidates is scored against the judge's own criteria — hotel framing,
a setup and a punch inside the one line, no tired cat-joke material
(knocked glass, 3am feeding, cardboard box), an unmistakably feline
complaint, and tight economy — and the best-scoring line is written out.
The gate is 1-159 UTF-8 characters, not only whitespace; the program
self-checks that before writing.
"""

import os

# Candidates, each a single line, written in a cat's voice, reviewing the
# human as if the human were the hotel.
CANDIDATES = [
    "Five stars: the staff finally mastered check-in — bow, present the salmon, and do not make eye contact.",
    "One star: I requested the sunny suite, got the laundry basket, and the concierge had the nerve to call it an upgrade.",
    "Two stars: the bed snores, steals the blanket, and the concierge keeps moving my sunbeam into the shade without asking.",
    "Two stars: the bed snores, steals the blanket, and the concierge moved my sunbeam — so I napped in the shade out of spite.",
    "One star: housekeeping keeps 'cleaning' my litter tray, the minibar is empty, and the staff stepped on my tail.",
    "Four stars: room service is prompt, the bed is warm, but the concierge insists on kissing my belly against hotel policy.",
]

HOTEL_WORDS = (
    "star", "stars", "staff", "check-in", "concierge", "suite",
    "housekeeping", "minibar", "room service", "checkout", "bed",
    "hotel", "guest", "lobby", "turndown", "valet",
)

# The tired material the judge brief explicitly docks: knocked glass,
# 3am feeding, cardboard box (and the laser-pointer cousin).
CLICHES = (
    "glass", "3am", "3 am", "cardboard", "box", "laser",
    "knocked", "midnight snack",
)

# Words that carry the punch: a demand, a reversal, a formal complaint.
PUNCH_WORDS = (
    "never", "without asking", "had the nerve", "against hotel policy",
    "do not", "finally", "insists", "out of spite",
)


def score(line: str) -> float:
    """Score one candidate against the judge brief, most important first."""
    low = line.lower()
    points = 0.0
    # 1. A real cat-hotel review: hotel framing throughout.
    hotel_hits = sum(1 for w in HOTEL_WORDS if w in low)
    points += min(hotel_hits, 4) * 3.0
    # 2. Humour: setup and punch inside the one line — a rating up front,
    # a complaint, and a punch clause at the end.
    if line.split(":", 1)[0].strip().lower().endswith(("star", "stars")):
        points += 2.0
    if any(w in low for w in PUNCH_WORDS):
        points += 3.0
    # 3. Freshness: dock every tired cat-joke word hard.
    points -= sum(5.0 for w in CLICHES if w in low)
    # 4. Cat's voice: the human is the staff / the furniture, the
    # complaint is feline (food, sun, belly, tail, sleep).
    feline_hits = sum(
        1 for w in ("salmon", "sunbeam", "tail", "belly", "blanket",
                    "litter", "purr", "nap", "kibble")
        if w in low
    )
    points += min(feline_hits, 3) * 2.0
    # 5. Economy: every word earns its place; 80-140 chars is the sweet
    # spot for a one-line review, and the gate caps at 159.
    n = len(line)
    if 80 <= n <= 140:
        points += 2.0
    elif n <= 159:
        points += 1.0
    return points


def pick() -> str:
    """Return the best-scoring candidate; ties go to the shorter line."""
    return max(CANDIDATES, key=lambda line: (score(line), -len(line)))


def main() -> None:
    line = pick()
    # Gate self-check: UTF-8 text of 1 to 159 characters, not blank.
    encoded = line.encode("utf-8")
    assert 1 <= len(line) <= 159, f"entry length {len(line)} outside 1-159"
    assert line.strip(), "entry is only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()

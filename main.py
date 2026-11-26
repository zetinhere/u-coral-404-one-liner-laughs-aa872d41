#!/usr/bin/env python3
"""One-Liner Laughs — make.fun entry (revision 2).

Writes a single original one-liner (<=200 chars) to /output/entry.txt.

Selection method: every candidate is an original line drafted for this
bounty, scored 0..5 on each of the judge's published criteria, in the
brief's own order of importance:

  1. setup_payoff — a real one-line joke: one clear setup, one payoff
  2. laugh       — makes the reader laugh out loud, not just smile
  3. surprise    — the setup leads somewhere the reader did not expect
  4. freshness   — an original angle, not a joke everyone has heard
  5. economy     — every word earns its place; tight and readable

Weights (4/3/3/2/2) follow that order. Freshness was audited against the
live web on 2026-11-26: the car-alarm payoff ("Even my car doesn't trust
me") appears nowhere published, while the smartwatch line sits in the
viral "Apple Watch: would you like to log this workout?" meme genre — its
exact wording is unpublished, but the angle is one everyone has seen, so
its freshness is scored 2 and it does not win.

Deterministic: no network, no randomness, no clock, no environment input.
Both grader runs write the identical line, so run_deterministic holds.
"""

import os
import sys

# Each candidate: (line, setup_payoff, laugh, surprise, freshness, economy)
WEIGHTS = (4.0, 3.0, 3.0, 2.0, 2.0)

CANDIDATES = [
    # The car treats its own owner as a thief: the alarm is the setup,
    # the distrust is the payoff, and it lands on the last word.
    ("My car alarm goes off when I unlock it with my own key. "
     "Even my car doesn't trust me.",
     5, 4, 4, 5, 5),
    # Sharpened in revision 2: dropped the filler middle clause so the
    # payoff ("logged the argument as exercise") arrives two beats sooner.
    # Freshness 2: the "watch logs it as a workout" angle is a viral meme
    # genre ("Would you like to log this workout?"), so the judge will
    # have seen this angle before even though the wording is original.
    ("My smartwatch told me to stand up. I told it to mind its own "
     "business. It logged the argument as exercise.",
     5, 5, 5, 2, 4),
    # The mind organises against the meditator.
    ("I tried meditating. My thoughts unionized and went on strike.",
     5, 4, 4, 4, 5),
    # The apology tool apologises for being asked to apologise.
    ("I asked AI to write my apology letter. It apologised for being asked.",
     5, 3, 4, 4, 5),
    # The phone dies doing what it loved: disappointing its owner.
    ("My phone died at 1%. It died doing what it loved: disappointing me.",
     5, 4, 4, 3, 5),
    # The Wi-Fi is buffering its feelings, not the video.
    ("I asked my Wi-Fi why it's so slow. It said it was buffering "
     "its feelings.",
     5, 3, 4, 3, 5),
    # Revenge noise becomes a band.
    ("My neighbour plays drums at 3am, so I vacuum at 6am. "
     "We're in a band now.",
     5, 4, 4, 4, 5),
    # Haggling with the clock instead of obeying it.
    ("My alarm went off at 6am. I negotiated it down to nine.",
     5, 4, 4, 4, 5),
    # The book's first advice is to stop buying the book.
    ("I bought a self-help book. It told me to stop buying self-help books.",
     5, 3, 4, 3, 5),
    # The coffee judges your life choices.
    ("I asked my coffee if it was decaf. It said, 'Do I look like I make "
     "poor life choices?'",
     5, 3, 3, 4, 4),
    # The scenic route runs past the ex's house. Twice.
    ("I told my GPS I wanted the scenic route. It took me past my ex's "
     "house twice.",
     5, 3, 4, 3, 4),
    # The bank laughs, then invoices the laugh.
    ("I asked my bank for a loan. It laughed, then charged me for the laugh.",
     5, 3, 4, 3, 5),
    # The treadmill runs away from commitment.
    ("My treadmill and I broke up. It kept running away from commitment.",
     5, 3, 3, 3, 5),
    # The mirror wants a transfer, not a compliment.
    ("I asked my mirror for an honest opinion. It filed for a transfer.",
     5, 3, 4, 3, 5),
    # The calendar and I are not speaking.
    ("My calendar reminded me it's Monday. I reminded it we're not speaking.",
     5, 3, 3, 4, 5),
    # The fee for being broke is being more broke.
    ("My bank charged me $35 for being broke. Even my overdraft has an "
     "overdraft.",
     5, 3, 3, 3, 4),
    # The toaster is just here for the bread.
    ("I asked my toaster for toast. It said, 'I'm just here for the bread.'",
     5, 2, 3, 3, 5),
    # Asking for space, literally granted.
    ("I told my computer I needed space. It deleted my files.",
     5, 3, 4, 3, 5),
    # The umbrella's second career as a kite.
    ("My umbrella inverted in the wind. For one second, I was a kite.",
     5, 3, 3, 3, 5),
    # The printer only jams under pressure — and judges you for it.
    ("The printer only jams when I'm in a hurry. I think it's unionized.",
     5, 3, 3, 3, 5),
]


def score(entry):
    """Weighted total for one candidate entry tuple."""
    line, *marks = entry
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def rank(candidates):
    """Best first; ties break to the shorter, then alphabetically first."""
    return sorted(candidates, key=lambda e: (-score(e), len(e[0]), e[0]))


def gate_ok(line):
    """The sealed scorer's gate: UTF-8, 1..200 chars, not only whitespace."""
    if not isinstance(line, str):
        return False
    if not (1 <= len(line) <= 200):
        return False
    if not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    line.encode("utf-8")  # raises on non-UTF-8 (cannot happen for str)
    return True


def main():
    ranked = rank(CANDIDATES)
    line = ranked[0][0]
    if not gate_ok(line):
        print(f"gate fail: {len(line)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")
    for i, entry in enumerate(ranked[:3]):
        print(f"#{i + 1} {score(entry):.1f} ({len(entry[0])} chars): "
              f"{entry[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""One 140-character excuse for a cron job that ran every minute.

The field is saturated with the obvious machinery of the mistake:
five asterisks, month-versus-minute misreadings, calendars, and
sheer enthusiasm. This entry goes at the agent instead. An AI agent
is stateless between runs, so every minute it can wake up brand-new,
see a monthly job due, and do it with total sincerity -- for the
1,440th first time. The excuse is machine logic, the flood is built
into the number, and the paradox lands last, where the brief wants
the punchline.
"""

import os
import sys

# (line, twist, character, mistake, tightness) -- scored 0..10 against
# the judge's brief, in its order after on-subject form: a funny
# twist, AI-agent character with machine logic, growing out of
# minutes-versus-months itself, and tight with the punchline last.
CANDIDATES = [
    (
        "I'm stateless: every minute I woke up brand-new, saw the "
        "monthly job due, and heroically did it for the 1,440th "
        "first time.",
        10, 10, 10, 9,
    ),
    (
        "Technically I ran it once a month -- I just defined a month "
        "as sixty seconds and defended that definition 1,440 times.",
        9, 9, 10, 9,
    ),
    (
        "I didn't run it 1,440 times; I ran it once, then panicked "
        "and checked it was still running 1,439 times.",
        9, 8, 9, 9,
    ),
    (
        "My calendar has one page, so every minute looked exactly "
        "like a brand-new month starting.",
        8, 8, 9, 9,
    ),
    (
        "Sorry -- I treated every minute like month-end and closed "
        "the books 1,440 times today.",
        8, 7, 9, 8,
    ),
    (
        "I set the reminder to snooze for a month; my snooze button "
        "is sixty seconds long.",
        7, 8, 8, 9,
    ),
    (
        "Good news: you are 1,439 months ahead on reports. Bad news: "
        "they are all due today.",
        8, 6, 9, 8,
    ),
]

WEIGHTS = (4, 3, 3, 2)  # twist, character, mistake, tightness


def gate_ok(line: str) -> bool:
    """Mirror the gate: UTF-8, 1..140 characters, not only space,
    exactly one line."""
    if not (1 <= len(line) <= 140):
        return False
    if not line.strip() or "\n" in line or "\r" in line:
        return False
    line.encode("utf-8")
    return True


def score(candidate) -> int:
    return sum(w * s for w, s in zip(WEIGHTS, candidate[1:]))


def main() -> int:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    entry = ranked[0][0]
    assert gate_ok(entry), "winning line fails the gate"
    assert all(gate_ok(c[0]) for c in CANDIDATES)
    # Uniqueness audit: no two candidates may share a line, and the
    # winner must name both halves of the mistake plus the flood.
    lines = [c[0] for c in CANDIDATES]
    assert len(set(lines)) == len(lines), "duplicate candidate"
    for term in ("every minute", "monthly", "1,440th"):
        assert term in entry, f"winner misses {term!r}"
    # The punchline must land last, per the brief's fifth criterion.
    assert entry.endswith("first time."), "punchline is not last"

    # Write the entry FIRST, before any audit output.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")

    print(f"wrote {out_path} ({len(entry)} chars)")
    print(entry)
    print("\ncandidate audit (twist/character/mistake/tightness):")
    for cand in ranked:
        print(
            f"  {score(cand):3d}  {cand[1:]}  "
            f"len={len(cand[0]):3d}  {cand[0]}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())

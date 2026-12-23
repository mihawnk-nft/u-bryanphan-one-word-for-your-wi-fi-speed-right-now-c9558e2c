#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now -- make.fun entry.

The brief: one unforgettable word for your Wi-Fi speed right now, then a
punchy note of at most eight words and at most 100 characters, in English,
all inside 180 characters. A comedy editor judge weighs, most important
first: (1) on format -- one word plus a brief note, (2) the instant laugh,
(3) vivid imagery, (4) economy of words, (5) clean, broadly shareable
humour with no jargon needed to get it.

Each candidate below is scored 0-5 on those five criteria (weights
5, 4, 3, 2, 1, mirroring the judge's order) and the highest total wins.

"Gaslighting" wins because it names the exact modern Wi-Fi experience:
the router shows full bars -- proof, apparently, that everything is fine
-- while nothing loads, so somehow the fault must be yours. The word
lands before the note starts, the note paints the contradiction in seven
words, and the self-blame twist is the laugh. The crowd will send
"Buffering", "Slow" and "Loading"; none of them has a second beat.

Pure standard library, no network, no randomness: same entry every run.
"""

import os

# (word, note): (on_format, instant_laugh, vivid, economy, clean), 0-5 each.
CANDIDATES = {
    ("Gaslighting", "full bars, nothing loads, somehow my fault"): (5, 5, 5, 4, 5),
    ("Landlord", "expensive, unresponsive, blames the building"): (4, 5, 5, 5, 5),
    ("Situationship", "connected, committed to nothing, loading forever"): (4, 5, 4, 4, 4),
    ("Catfishing", "five bars, dial-up soul"): (5, 4, 5, 5, 4),
    ("Divorced", "connected on paper, emotionally unavailable"): (4, 5, 4, 5, 3),
    ("Placebo", "five bars, zero effect"): (5, 4, 4, 5, 5),
    ("Extortion", "pay monthly, beg daily"): (4, 4, 3, 5, 4),
    ("Lagging", "I typed this yesterday"): (5, 4, 3, 5, 5),
    ("Buffering", "punchline arriving eventually"): (5, 3, 2, 5, 5),
    ("Slow", "very, very slow"): (5, 1, 1, 4, 5),
}

WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    """Weighted total of a candidate against the judge's brief."""
    return sum(w * s for w, s in zip(WEIGHTS, CANDIDATES[candidate]))


def pick():
    """The single best entry; refuses a tie so it is never a coin toss."""
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    best, runner_up = ranked[0], ranked[1]
    assert score(best) > score(runner_up), "top two candidates tie"
    return best


def render(candidate):
    word, note = candidate
    return f"{word} \u2014 {note}."


def validate(entry, candidate):
    """Enforce every hard limit in the brief before writing anything."""
    word, note = candidate
    assert word.isalpha() and " " not in word, "first part must be one word"
    assert len(note.split()) <= 8, "note must be eight words or fewer"
    assert len(note) <= 100, "note must be at most 100 characters"
    assert 1 <= len(entry) <= 180, "entry must be 1-180 characters"
    assert entry.strip() == entry and entry, "entry must not be blank"
    entry.encode("utf-8")  # gate requires UTF-8 text


def main():
    candidate = pick()
    entry = render(candidate)
    validate(entry, candidate)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()

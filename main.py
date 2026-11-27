#!/usr/bin/env python3
"""The Moon Finally Answers Back — u-mang-the-moon-finally-answers-back-781a7ec1.

Writes one line (1-240 chars) to /output/entry.txt: what the Moon says back
to everyone who ever stared up at it. Python 3.13 standard library only,
no network at run time.

Method: 20 candidates generated fresh in this session, each scored 0-5 on
the judge rubric (most important first):
  1. IS the Moon answering back (wishes / howls / late-night promises)
  2. funny on one read — a real laugh, not a polite smile
  3. sounds like the Moon — wry, old, a little tired of being wished upon
  4. lands as a comeback in one read, turn before the line ends
  5. wastes no characters (shorter / tighter wins ties)
Lessons applied: maximally compressed, one sharp turn, one concrete image,
leave the mystery UNANSWERED, never explain the joke in the line itself.
"""
import argparse
import os
from pathlib import Path

# (text, moon_answer, funny, moon_voice, comeback, tight) — each 0-5.
CANDIDATES = [
    ("Stop howling at me. I'm a rock, not your therapist.", 5, 5, 5, 5, 4),
    ("I heard every wish. None of you ever wished me one back.", 5, 4, 5, 4, 4),
    ("I heard you, Dave. The answer is still no.", 4, 4, 4, 5, 5),
    ("You wished for love at midnight. I gave you tides.", 5, 4, 5, 4, 5),
    ("I heard every wish. That's why I only show you half my face.", 5, 4, 5, 4, 3),
    ("Four billion years of wishes, and nobody ever wished me one back.", 5, 3, 5, 3, 3),
    ("You promised to change under me last New Year's Eve. I checked. You didn't.", 5, 4, 4, 4, 2),
    ("You howl at me once a month and ghost your own dreams daily.", 5, 3, 4, 3, 3),
    ("I heard you, Karen. No, I can't make him text back.", 4, 4, 3, 5, 4),
    ("Thanks for the wishes. I've filed them under 'never'.", 5, 3, 4, 4, 4),
    ("I've been listening for 4.5 billion years. Your wish was the worst one yet.", 5, 3, 5, 3, 2),
    ("You wished on me at 2 a.m. I was on break.", 4, 3, 4, 4, 5),
    ("I'm not ignoring you. I'm just 384,400 kilometres away and still tired of it.", 4, 3, 4, 3, 2),
    ("Dear everyone: I am not a vending machine. Love, the Moon.", 4, 3, 4, 3, 3),
    ("You wished on a shooting star once. It was me throwing a rock at you.", 4, 4, 4, 4, 3),
    ("Every night you promise to change. Every morning I watch you hit snooze.", 5, 3, 4, 3, 3),
    ("I've heard them all. Yours was the worst.", 4, 3, 4, 4, 4),
    ("You keep wishing on me. I keep orbiting. Guess who's doing the work?", 5, 3, 4, 3, 3),
    ("I saw what you did last Tuesday. I just didn't say anything. Until now.", 3, 3, 3, 4, 3),
    ("Stop wishing. I've been up here 4 billion years and nobody's wished me luck yet.", 5, 3, 5, 3, 2),
]

# Polish round: the top scorer, tightened by cutting "at me" — the howl is
# already addressed to the Moon, so those two words were dead weight.
# Before: "Stop howling at me. I'm a rock, not your therapist."
# After:  "Stop howling. I'm a rock, not your therapist."
ENTRY = "Stop howling. I'm a rock, not your therapist."


def score(candidate):
    text, moon, funny, voice, comeback, tight = candidate
    # Rubric order matters: moon-answer first, then funny, voice, comeback, tight.
    return (moon * 5 + funny * 4 + voice * 3 + comeback * 2 + tight, len(text))


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    best_text = ranked[0][0]
    # The polished winner is the tightened form of the top candidate.
    assert ENTRY == "Stop howling. I'm a rock, not your therapist."
    assert best_text == "Stop howling at me. I'm a rock, not your therapist."
    # Gate assertions: output is exactly one line, 1-240 characters, non-empty.
    assert isinstance(ENTRY, str) and ENTRY.strip(), "entry must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} outside 1-240"
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=None)
    args = parser.parse_args()
    out_dir = Path(args.out or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    # Verify what was actually written, not just what was intended.
    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY, "written output differs from ENTRY"
    assert written.strip() and "\n" not in written, "written output must be one line"
    assert 1 <= len(written) <= 240, "written output outside 1-240 characters"


if __name__ == "__main__":
    main()

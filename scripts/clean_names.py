#!/usr/bin/env python3
"""Rebuild data/names.txt from the raw Indian first names list.

Rules (all deliberate, none clever):
  lowercase and dedupe; keep a-z only; length 3 to 16;
  no letter repeated 3 times in a row; no run of 5+ consonants (y counts as a vowel);
  drop a short hand list of obvious garbage.
Western or plain-English entries are dropped too (WESTERN_OR_ENGLISH below).
Run:  python scripts/clean_names.py
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw", "indian_first_names_cleaned.csv")
OUT = os.path.join(ROOT, "data", "names.txt")
HAND_DROP = {"ezsya", "vygha", "paywastun", "unquda", "clemira", "jhuugubai", "jhaguubai"}

WESTERN_OR_ENGLISH = set("""
aiden daniel david deborah elizabeth emily emma ethan grace hannah jacob james jayden john karen kayla kevin liam logan maria marie martha mary nancy natalie pamela rose ruth samantha sarah sharon thomas victoria hard said
""".split())

rows = [r.strip().lower() for r in open(RAW, encoding="utf-8").read().splitlines()[1:]]
keep, dropped = set(), {"nonalpha": 0, "length": 0, "repeat": 0, "consonants": 0, "hand": 0, "western": 0}
for w in rows:
    if not re.fullmatch(r"[a-z]+", w): dropped["nonalpha"] += 1
    elif not 3 <= len(w) <= 16: dropped["length"] += 1
    elif re.search(r"(.)\1\1", w): dropped["repeat"] += 1
    elif re.search(r"[^aeiouy]{5,}", w): dropped["consonants"] += 1
    elif w in WESTERN_OR_ENGLISH: dropped["western"] += 1
    elif w in HAND_DROP: dropped["hand"] += 1
    else: keep.add(w)
open(OUT, "w").write("\n".join(sorted(keep)) + "\n")
print(f"raw rows {len(rows)}, unique kept {len(keep)}, dropped {dropped}")

#!/usr/bin/env python3
"""Entry for The One-Sentence Office Joke-Off (make.fun).

Writes one original one-sentence office joke to /output/entry.txt.
Self-contained: no network, no secrets, no files outside this repo.
The joke must pass the sealed gate: 1 to 199 characters of UTF-8 text.
"""
import os

JOKE = "I asked IT for a second monitor on Monday and by Friday they had sent a 22-page form, a ticket number, and a single sticky note saying approved in spirit."

# Self-check the gate before writing: a 1-199 character, non-blank entry.
assert 1 <= len(JOKE) <= 199 and JOKE.strip(), "joke must be 1-199 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE)

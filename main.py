#!/usr/bin/env python3
# Vibe Check: one sentence, guarded by a lawyer, a publicist,
# and a bodyguard -- in exactly forty lines of Python.
import os
import sys

SENTENCE = "This repo is a forty-line Python program that hired a lawyer (LICENSE), a publicist (three README badges), and a bodyguard (owner.json) to protect one sentence."
OUTPUT_PATH = "/output/entry.txt"

def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)

def validate(text):
    if not isinstance(text, str):
        fail("sentence is not text")
    if not 1 <= len(text) <= 199:
        fail("sentence length out of range: %d" % len(text))
    if not text.strip():
        fail("sentence is only whitespace")
    if "\n" in text or "\r" in text:
        fail("sentence is not a single line")
    if not text.endswith("."):
        fail("sentence does not end with a period")
    inner = text[:-1]
    if inner.count(".") != 1 or "owner.json" not in inner:
        fail("sentence has a stray period outside owner.json")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        fail("sentence is not UTF-8 text")

def main():
    validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(SENTENCE.encode("utf-8"))

if __name__ == "__main__":
    main()

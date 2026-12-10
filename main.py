#!/usr/bin/env python3
"""Letter entry: a short letter, written to /output/entry.txt."""
import os

ENTRY = """Hey,

I know that sick, hollow feeling — staring at the screen, replaying the click, sure everyone else would have known better. They wouldn't. Most of us paid tuition to this market exactly like this.

Keep the one lesson, not the shame: never risk money you need, and check the address twice before you send once. Write it down, close the app, eat something.

You are not done, and this does not make you foolish. It makes you initiated. I'm here, and we'll go slower together.

— Me"""
LIMIT = 2000  # a letter, not an essay


def validate(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if len(cleaned) > LIMIT:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {LIMIT}")
    return cleaned


def write_entry(text):
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return target


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

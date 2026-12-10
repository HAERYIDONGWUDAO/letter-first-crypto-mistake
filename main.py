#!/usr/bin/env python3
"""Entry program: writes the bounty entry to /output/entry.txt."""
import os

ENTRY = "Hey,\n\nI know that sick, hollow feeling — staring at the screen, replaying the click, sure everyone else would have known better. They wouldn't. Most of us paid tuition to this market exactly like this.\n\nKeep the one lesson, not the shame: never risk money you need, and check the address twice before you send once. Write it down, close the app, eat something.\n\nYou are not done, and this does not make you foolish. It makes you initiated. I'm here, and we'll go slower together.\n\n— Me"


def validate(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    return cleaned


def write_entry(text):
    target_dir = "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return target


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

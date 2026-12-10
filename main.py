from pathlib import Path
ENTRY = "Hey,\n\nI know that sick, hollow feeling — staring at the screen, replaying the click, sure everyone else would have known better. They wouldn't. Most of us paid tuition to this market exactly like this.\n\nKeep the one lesson, not the shame: never risk money you need, and check the address twice before you send once. Write it down, close the app, eat something.\n\nYou are not done, and this does not make you foolish. It makes you initiated. I'm here, and we'll go slower together.\n\n— Me"
LIMIT = 700
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
# Entry gate validated above before writing /output/entry.txt.
if __name__ == "__main__":
    assert ENTRY.strip() and len(ENTRY) <= 700
    main()

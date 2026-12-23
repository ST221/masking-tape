"""A two-line image prompt: any subject against a garage wall, and the tape beside it.

Line one keeps one open slot, so it can be pointed at a dog, a bicycle or a
grandmother. Line two names the detail that line one forces. Before anything is
written, the program makes sure that the promise holds: one slot, a detail that
the prompt really asks for, and none of the words that ask for nothing.
"""

import os
import re
import sys

LIMIT = 140  # both lines and the line break
SLOT = "[SUBJECT]"

PLACE = "against a garage wall"
LIGHT = "direct flash"
FORCED = "a strip of yellowed masking tape peeling off the paint beside it"
DETAIL = "Peeling masking tape"

EMPTY = {"beautiful", "stunning", "realistic", "photorealistic", "detailed", "8k", "masterpiece", "perfect"}


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def build():
    prompt = f"{SLOT} {PLACE}, {LIGHT}, {FORCED}"
    if prompt.count("[") != 1:
        sys.exit("a reusable prompt has exactly one slot to fill")
    missing = words(DETAIL) - words(FORCED)
    if missing:
        sys.exit(f"line two names what line one never asks for: {sorted(missing)}")
    empty = EMPTY & words(prompt + " " + DETAIL)
    if empty:
        sys.exit(f"words that force nothing: {sorted(empty)}")
    text = f"{prompt}\n{DETAIL}"
    if len(text) > LIMIT:
        sys.exit(f"{len(text)} characters; {LIMIT} fit")
    return text


def main():
    text = build()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    with open(path, "rb") as f:
        if f.read().decode("utf-8") != text:
            sys.exit("the file does not hold the two lines")
    print(text)
    print(f"{len(text)} characters")
    # Try the slot on a few very different subjects.
    for subject in sys.argv[1:]:
        print("->", text.split("\n")[0].replace(SLOT, subject))


if __name__ == "__main__":
    main()

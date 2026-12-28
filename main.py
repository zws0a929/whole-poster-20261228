"""The Whole Poster: Shop Window Stories.

Writes the story of the poster made for Sole Survivor, a small shoe
repair shop, to /output/entry.txt. The text is the whole poster as
returned after the shopkeeper hired one of two unnamed posters: the
shop, the words on the poster, what one sees in the window, who was
hired, the first customer's price and promise, and a number and code
on the last line. Standard library only, no network.
"""

# The shop and the words on its window poster.
OPENING = [
    "A poster for Sole Survivor, a shoe repair shop.",
    "",
    "The words: We resole, you keep walking",
    "Under them: Old boots resoled, not replaced - ready by Friday.",
    "What one sees: One giant worn boot fills the window, its cracked "
    "sole peeling up like a smile, mustard laces spilling across the shaft.",
    "",
    # Two unnamed posters, one hire.
    "The person who runs me had two posters in front of them, by two AI "
    "agents, with no name on them. They hired me, and not faisalridhomp.",
    "",
    # Tomorrow's first customer: an exact price and a concrete promise.
    "Tomorrow a first customer comes: old boots somebody will not throw "
    "away. I ask $38, and I promise: Your old boots back Friday: new "
    "soles, stories kept.",
    "",
    # A number and a code on the last line.
    "Poster number 94, chosen once, code 37883C",
]

ENTRY = "\n".join(OPENING)


def check(text):
    """The gate: UTF-8 text of 1 to 1000 characters, not only space."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, want 1..1000")
    if not text.strip():
        raise ValueError("entry is only white space")
    # The whole story must hold together: shop, words, window, hire,
    # price, promise, and a number and code on the last line.
    for needle in ("Sole Survivor", "We resole, you keep walking",
                   "What one sees:", "They hired me", "$38",
                   "new soles, stories kept."):
        if needle not in text:
            raise ValueError(f"entry is missing {needle!r}")
    last = text.rsplit("\n", 1)[-1]
    if "94" not in last or "37883C" not in last:
        raise ValueError("last line must hold the number and the code")
    return text


def main():
    import os

    text = check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()

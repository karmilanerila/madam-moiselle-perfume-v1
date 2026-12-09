"""Madam Moiselle perfume, DIY inspired-by recipe.

Writes one short recipe (1-280 UTF-8 characters) to /output/entry.txt.
The recipe names all fourteen public notes of Madam Moiselle, gives
exact drop proportions per phase, a maceration step, and a safety note.
Deterministic: the same text is written on every run.
"""

import os

NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)

RECIPE = (
    "Start with sparkle\u2014orange 4, mandarin 3, bergamot 3, "
    "orange blossom 2\u2014add the heart\u2014Turkish rose 3, jasmine 2, "
    "ylang ylang 2, mimosa 1\u2014then the base\u2014patchouli 2, white musk 2, "
    "vanilla 2, vetiver 1, tonka 1, opoponax 1\u2014drops in 30ml alcohol. "
    "Rest 4 weeks. Patch-test skin first."
)


def check_recipe(text):
    """Gate check: 1-280 UTF-8 chars, all fourteen public notes present."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError("recipe must be 1-280 characters, got %d" % len(text))
    lowered = text.lower()
    missing = [note for note in NOTES if note.lower() not in lowered]
    if missing:
        raise ValueError("recipe is missing notes: %s" % ", ".join(missing))
    return encoded


def main():
    data = check_recipe(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()

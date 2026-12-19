"""Permanently Out of Stock — a one-liner entry.

The joke: a smart fridge keeps the household grocery list and, after
noticing a fourth trip to its door at 2 AM, reports the pattern to the
family group chat. Rather than confess, the narrator pretends the
fridge has helpfully added self-control to the shopping list, only for
the app to deliver the verdict that it is permanently out of stock.
The punchline lands last, in the app's flat retail language, and the
entry deliberately avoids the crowded cheese, leftovers, and fridge
light lanes in favour of the grocery-list angle. The fridge never
scolds outright; it simply treats a character trait like inventory,
which makes the judgement feel colder and funnier.
"""

import os

ENTRY = "Fourth visit at 2 AM, so I've added self-control to the grocery list — the app says it's permanently out of stock."


def validate(entry):
    """Check the entry obeys the one-liner rules."""
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must have no surrounding whitespace"
    assert 1 <= len(entry) <= 180, "entry must be 1..180 characters"
    assert entry.endswith("."), "entry must end with a period"
    return entry


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        path = os.path.join(fallback, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

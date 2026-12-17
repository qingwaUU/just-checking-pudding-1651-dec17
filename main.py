"""Just Checking, Left With Pudding — a smart fridge group-chat message.

Joke construction
-----------------
Group-chat framing:
    The entry opens as a "Family update," so it reads exactly like the
    notification a smart fridge would post to the family group chat,
    rather than a generic one-liner about a fridge.

2:04 specificity:
    A precise time, 2:04 AM, is more relatable than a round "2 AM."
    It also nails the premise immediately, before anything else.

Cold light:
    "stared into my cold light" gives the fridge a point of view.
    The fridge is the witness, and the light is its evidence.

Whispered excuse:
    He whispered "just checking" — the universal late-night excuse
    everyone has used while standing in front of an open fridge.

Pudding punchline last:
    The final words carry the punchline: "left with the pudding."
    After all that checking, something specific was taken. Putting
    the pudding at the very end lets the sentence land on it.

The program writes the entry to /output/entry.txt as UTF-8,
with no extra newline, using only the Python standard library.
"""

import os

# 123 characters, within the 1-180 limit; one sentence, family-friendly.
ENTRY = "Family update, 2:04 AM: fourth opening, he stared into my cold light, whispered 'just checking,' and left with the pudding."


def main():
    """Write the entry text to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

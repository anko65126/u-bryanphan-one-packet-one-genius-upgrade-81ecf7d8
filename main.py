"""One Packet, One Genius Upgrade entry.

Writes the single-sentence entry to /output/entry.txt.
"""

import os

ENTRY = (
    "Bloom chili crisp and a crushed garlic clove in the packet's oil "
    "for 40 seconds, then whisk in a raw egg yolk off the heat so the "
    "broth turns glossy and clings to every strand."
)


def write_entry(path="/output/entry.txt"):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()

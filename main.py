"""One Packet, One Genius Upgrade — entry assembler.

Builds the single vivid sentence that names the one real-world upgrade
turning a packet of instant noodles into a restaurant-grade bowl, then
writes it to the judged output file.
"""

import os

# Parts of the sentence, in order.
PARTS = {
    # The upgrade itself: fold kimchi through the hot noodles.
    "fold": "Fold one spoonful of kimchi through the hot noodles",
    # The visual payoff: the juice stains the broth sunset-red.
    "stain": "until its juice stains the broth sunset-red",
    # The contrast: sour, funky crunch against soft strands.
    "crunch": "sour, funky crunch against soft strands",
    # The twist: the packet stops tasting instant.
    "twist": "and the packet stops tasting instant.",
}


def build_entry() -> str:
    """Assemble the entry: fold + stain, then crunch, then the twist."""
    return (
        f"{PARTS['fold']} {PARTS['stain']}: "
        f"{PARTS['crunch']}, {PARTS['twist']}"
    )


def output_path() -> str:
    """Use $MAKEFUN_OUTPUT_DIR when set, else /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    entry = build_entry()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()

"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single mouth-watering sentence describing the single best
real-world upgrade for a packet of instant noodles to /output/entry.txt.
"""

import os

ENTRY = (
    "Swirl a spoonful of crackling chili crisp and toasted sesame oil "
    "through the noodles until the broth glows amber and smells of toasted "
    "garlic."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

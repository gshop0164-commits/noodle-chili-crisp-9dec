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

# The gate requires 1-180 characters; fail loudly instead of shipping bad text.
assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

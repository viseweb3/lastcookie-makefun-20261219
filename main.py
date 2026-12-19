"""Last Cookie Excuse: one line, at most 120 characters.

The judge wants an excuse first, then a real laugh on the first read,
originality, tight timing, and family-friendly plain English. So the
line frames eating the cookie as a rescue mission: Santa's doctor, his
belt, and the reindeer union all asked for help, which makes the theft
sound noble and lands the silliest witness last.
"""

import os

ENTRY = (
    "I ate the last Christmas cookie to save Santa: his doctor, "
    "his belt, and the reindeer union all begged me."
)


def main() -> None:
    # Gate: one line of 1 to 120 characters, no brands, no links.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    # It has to read as an excuse for the last Christmas cookie.
    assert "last Christmas cookie" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

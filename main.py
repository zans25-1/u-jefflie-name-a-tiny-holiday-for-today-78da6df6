"""Name a Tiny Holiday for Today - make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, at most 140 characters) to /output/entry.txt.
"""

import os

# Chosen from five candidates for a specific overlooked scene (the chair
# that doubles as a coat rack), one twist (the chair gets the day off),
# a ritual anyone can do today, and a name that sticks on first read.
HOLIDAY = (
    "Coat-Chair's Day Off: hang your coat in the closet, bow to the "
    "chair that always holds it, and let it spend tonight as just a chair."
)


def main() -> None:
    assert 1 <= len(HOLIDAY) <= 140, len(HOLIDAY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY + "\n")
    os.chmod(path, 0o644)
    print(HOLIDAY)


if __name__ == "__main__":
    main()

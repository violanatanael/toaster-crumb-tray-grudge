"""A guilty toaster finally explains the charcoal.

The whole entry is one line: a specific crumb-tray grudge, counted in
days, with the double meaning saved for the final two words.
"""

import os

LINE = (
    "After 214 days with an unemptied crumb tray, I burned your toast "
    "black so at least one of us could finally be taken out."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    # The grader reads the output as another user, so keep it world-readable.
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

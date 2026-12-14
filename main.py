"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "After 214 mornings of being slapped into snooze, I filed for a day off. "
    "HR is an AA battery, and she approved it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

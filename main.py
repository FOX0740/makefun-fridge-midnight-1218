"""Write one funny one-sentence line about opening the fridge at midnight.

The joke treats the midnight fridge check like refreshing a phone for
news that never comes, then lands on the half onion as the one
notification that can never be dismissed.
"""

import os


LINE = (
    "I open the fridge at midnight like I'm refreshing my phone: "
    "nothing new ever arrives, yet somehow the half onion still "
    "feels like a notification I can't dismiss."
)

MAX_CHARS = 280


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"
    assert line.endswith("."), "entry must be one complete sentence"
    assert not any(mark in line[:-1] for mark in ".!?"), (
        "entry must contain exactly one sentence"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()

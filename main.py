"""Write the cat's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "That mug was squatting in my sunbeam, so I served three taps "
    "of notice, then enforced the eviction with one paw — no appeal."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip() == LINE, "entry must not have surrounding space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

"""Writes the bus's one-sentence excuse for driving past your stop."""

import os

LINE = (
    "I saw you waving at your stop, but I had forty people aboard, "
    "a green light I hadn't caught since Tuesday, and a cyclist on "
    "my left I absolutely refused to let win."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

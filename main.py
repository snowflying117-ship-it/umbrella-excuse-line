"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "I held through a hundred polite drizzles, then the storm brought "
    "wind, witnesses and a bus splash - even umbrellas have a breaking "
    "point, and mine was horizontal."
)

assert 1 <= len(LINE) <= 200


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

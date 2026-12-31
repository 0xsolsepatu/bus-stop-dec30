"""The bus explains itself, in exactly one sentence."""

import os

EXCUSE = (
    "Sorry, mate, but you were half-hidden behind the timetable pole, "
    "waving with the hand clutching your lukewarm coffee, so in my "
    "rain-spotted wing mirror you looked less like a passenger and more "
    "like a stop sign that had at long last learned to wave back."
)


def main() -> None:
    text = EXCUSE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    print(EXCUSE)


if __name__ == "__main__":
    main()

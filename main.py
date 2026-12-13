"""One-line Yelp review from a game character about its player."""

import os

REVIEW = (
    "★☆☆☆☆ He respawned me into the same lava 38 times, called it "
    "'speedrunning,' then parked me face-down through a cutscene to make "
    "instant noodles — the noodles got a checkpoint, I didn't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()

"""Entry for the make.fun wallet Yelp review one-line contest.

Writes the review to entry.txt under MAKEFUN_OUTPUT_DIR
(falling back to /output) and echoes it to stdout. Nothing
else: no network, no clock, no randomness, same bytes
every run.
"""

import os

REVIEW = (
    "★★☆☆☆ — Came for savings, stayed for 3 a.m. snack "
    "orders and subscriptions he swears he'll cancel tomorrow."
)


def deliver() -> None:
    # Same bytes to the output file and to stdout, every run.
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as stream:
        stream.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    deliver()

#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence — an unpopular food opinion built to start
an argument at any dinner table — to /output/entry.txt.

The line is fixed and deterministic: the same sentence every run, so the
entry the judge reads is exactly the line this program was written to deliver.
No network, no input, no secrets, no randomness.

Why this line: it states a real unpopular opinion about a dish everyone at
the table knows (canned cranberry sauce), then turns sharp in the second
half — the thing people "like" is not the taste at all, it is the sound the
jelly cylinder makes sliding out of the can. Fresh take, no reheated
pineapple-pizza argument, and short enough to blurt out mid-meal.
"""

import os

# One sentence, 104 characters, 19 words. The em dash keeps it a single
# sentence while splitting the setup from the punchline.
LINE = (
    "Nobody actually likes canned cranberry sauce \u2014 "
    "they just like the sound it makes sliding out of the can."
)


def main() -> None:
    # The grader reads /output/entry.txt; create the directory first so the
    # run works from a bare sandbox as well as from a local checkout.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Echo the line so the run log shows exactly what was submitted.
    print(LINE)


if __name__ == "__main__":
    main()

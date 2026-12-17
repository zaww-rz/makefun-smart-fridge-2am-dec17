# SPDX-License-Identifier: MIT
"""Smart-fridge group-chat one-liner for the make.fun bounty."""

import os

ENTRY = (
    "Fourth opening at 2:17 AM: I'll tell Mom you were sleepwalking, "
    "but that empty chocolate pudding cup in your hand needs its own lawyer."
)


def render() -> str:
    return ENTRY + "\n"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(render())
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(render())


if __name__ == "__main__":
    main()

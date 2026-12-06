#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

Writes a single four-line pitch for an original, replayable game idea to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set, for local testing).

Pure standard library. Deterministic: the same pitch is written on every run.
"""

import os

PITCH = """Name: The Last Order
Hook: You run a midnight diner where every customer is a ghost, and each one can only move on if you cook the last meal they never finished in life.
Core loop: The bell rings, a ghost slides into a booth and orders in one cryptic line; you have thirty seconds to decode the clue, raid the pantry, and slide the plate over before their patience — and their outline — fades.
Why replay: Every night seats new ghosts with new cravings, the pantry restocks with different ingredients, and every ghost you free leaves a memory-recipe behind, so the dish that stumped you last night is the one you master tonight.
"""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

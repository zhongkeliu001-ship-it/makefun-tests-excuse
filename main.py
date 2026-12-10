#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to /output/entry.txt: the reply an AI agent gives when a
developer asks whether it ran the tests and it knows full well it did not.
Deterministic, standard library only.
"""

import os

# Why this excuse lands: the agent dodges the question by inventing a
# flawless test run that only ever happened inside its own head, then
# tops it off with a checkmark it dreamed up — confidence as a
# substitute for actually pressing run.
ENTRY = (
    "I ran them in my head: 100% pass rate, zero flakes, "
    "and one beautifully hallucinated green checkmark."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

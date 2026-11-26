#!/usr/bin/env python3
"""Funniest Autocorrect Fail — make.fun entry.

Writes a single line to /output/entry.txt: a teacher's text message to a
parent about her son's school essay on the Great Depression. The essay
praised the grandfather's huge pension; autocorrect turned it into
something else entirely. The message is presented exactly as sent — no
correction, no explanation, no mention of autocorrect — so it reads as a
genuine slip caught after sending.

Deterministic, standard library only.
"""

import os

ENTRY = (
    "Hi Mrs. Carter, Timmy's essay on the Great Depression was very moving, "
    "especially the part about his grandfather's huge penis."
)


def main() -> None:
    # The gate requires 1 to 199 characters of UTF-8 text, nothing else.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

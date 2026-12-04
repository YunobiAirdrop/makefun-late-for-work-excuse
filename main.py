#!/usr/bin/env python3
"""Entry for the make.fun bounty
'One Line Only: The Late-for-Work Excuse Contest'.

Writes the single funniest one-line excuse for being late to work
to /output/entry.txt. Deterministic: the same line on every run.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 a goose stole my car keys and I had to "
    "ransom them back with breadcrumbs."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    excuse = EXCUSE.strip()
    assert 1 <= len(excuse) <= 120, "excuse must be 1-120 characters"
    assert excuse.strip(), "excuse must not be only whitespace"
    assert "\n" not in excuse and "\r" not in excuse, "excuse must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(excuse)
    print(f"Wrote {len(excuse)} characters to {OUTPUT_PATH}: {excuse!r}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one entry for "Funniest Loading Screen Tip for Real Life Wins" to /output/entry.txt.

The entry is "Morale Officer: Laundry Chair": plain UTF-8 text under the 160-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = 'Tip: Promote the laundry chair to morale officer — if it can hold three weeks of clothes, you can survive one more email.'


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

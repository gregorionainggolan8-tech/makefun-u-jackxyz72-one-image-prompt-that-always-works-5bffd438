#!/usr/bin/env python3
"""Write the two-line reusable image prompt to /output/entry.txt.

Line 1 is a paste-ready prompt template: swap [subject] for a person,
animal, object, plant or machine and the camera, light and wall still
describe a believable picture. The one forced detail is caused by the
subject itself -- low side light throws its long shadow across the
cracked plaster -- so an image model cannot drop it without breaking
the lighting, and it works for any subject that can cast a shadow.
Line 2 names that detail. The whole file stays within the gate's
140-character cap, not just the prompt line.
"""

import os

PROMPT = (
    "[subject], eye-level 35mm photo, low warm side light, "
    "ochre-grey wall, a long shadow on cracked plaster"
)
DETAIL = "a long shadow on cracked plaster"


def main() -> None:
    text = PROMPT + "\n" + DETAIL
    assert len(PROMPT) <= 140, len(PROMPT)
    assert len(text) <= 140, len(text)
    assert text.count("\n") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

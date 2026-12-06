"""Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to a specific job by 2027
to /output/entry.txt. Deterministic: no clock, no env, no network.
"""

import os

LINE = "By 2027, the last human editor will be kept on staff solely to delete 'delve' from AI-written copy."


def main() -> None:
    # Gate self-check: RULES require 1-140 chars of UTF-8 text, not only
    # whitespace, a single sentence with no setup or explainer.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

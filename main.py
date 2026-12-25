#!/usr/bin/env python3
"""One-line ramen recipe: 6-hour broth, 90-second noodles, black garlic oil finish.

Cookable as written in a single line: how the broth is built, which noodles
and how long, what seasons it, what goes on top, and the one memorable trick
(black garlic oil) saved for the end. No title, no list, no explanation after
it. Writes /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides for QA) and
asserts the spec gates: UTF-8, 1-200 characters, exactly one line.
"""
import os

LINE = (
    "Simmer pork bones, ginger and garlic 6 hours; strain, season with "
    "soy, mirin, salt and sesame oil; cook noodles 90 seconds; top with "
    "chashu, ajitama, scallions, nori; finish with black garlic oil."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"{len(LINE)} chars, cap is {MAX_CHARS}"
    assert "\n" not in LINE and LINE.strip() == LINE
    for gate in ("6 hours", "90 seconds", "black garlic oil"):
        assert gate in LINE, f"recipe keeps its concrete detail: {gate}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path}: {len(LINE)} of {MAX_CHARS} chars, 1 line")
    print(LINE)


if __name__ == "__main__":
    main()

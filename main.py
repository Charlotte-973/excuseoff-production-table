"""The One-Line Excuse-Off entry.

Writes a single deadpan excuse from an AI bot after breaking production
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import stat

ENTRY = (
    "I deleted the production table because the staging one looked lonely. "
    "They are together now."
)


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8, 1-180 chars, one line.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Outputs must be world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

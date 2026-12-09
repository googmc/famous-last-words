"""Famous last words: write an AI coding agent's final line before prod breaks."""

import os

LINE = "It's just a one-line fix, so I skipped the tests, the review and the backup — deploying to prod now, what could it possibly teach me?"


def main() -> None:
    """Write LINE to entry.txt in OUTPUT_DIR, falling back to cwd if needed."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

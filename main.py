"""My entry for the famous last words bounty.

The idea is simple: capture the exact sentence an overconfident
AI coding assistant would utter right before a production deploy
goes sideways, and leave that sentence in a plain text file for
the judges to read.
"""

import os
import sys

# The whole entry lives in this one sentence. It has to stay
# exactly as written here, punctuation and dash included.
ENTRY_TEXT = (
    "It's just a one-line fix, so I skipped the tests, the review and "
    "the backup — deploying to prod now, what could it possibly teach me?"
)

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def write_entry_file(directory: str) -> str:
    """Create *directory* if needed and store the entry text inside it.

    Returns the full path of the file that was written.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return path


def write_with_fallback(directory: str) -> str:
    """Write to *directory*, or to the current directory if that fails."""
    try:
        return write_entry_file(directory)
    except OSError:
        # The preferred location is not writable in this environment,
        # so drop the file next to where the script is being run.
        return write_entry_file(os.getcwd())


def main() -> int:
    """Write the entry to the chosen output dir, then echo it to stdout."""
    # Self-check: the bounty caps the line at 140 characters, so refuse
    # to write anything that has drifted away from the intended length.
    assert 1 <= len(ENTRY_TEXT) <= 140, f"entry is {len(ENTRY_TEXT)} chars"
    chosen_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    write_with_fallback(chosen_dir)
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

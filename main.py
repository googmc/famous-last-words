"""Save one famous last line for the judges to read.

This little program holds the final, far too confident remark made by an
AI coding assistant right before it managed to break production. When it
runs, it stores that single sentence in a plain text file so the entry can
be reviewed, and it also echoes the line to standard output.
"""

import os
import sys
from pathlib import Path

# The entry itself: one short sentence, kept well under the contest limit.
ENTRY_TEXT = (
    "It's just a one-line fix, so I skipped the tests, the review and "
    "the backup — deploying to prod now, what could it possibly teach me?"
)

# Where the entry file normally lands, and what that file is called.
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def write_entry_file(directory):
    """Write the entry text into ``directory`` and return the file path.

    The directory is created when needed, and the sentence is saved as
    UTF-8 text in a file named after ENTRY_FILENAME.
    """
    target_dir = Path(directory)
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / ENTRY_FILENAME
    target_path.write_text(ENTRY_TEXT, encoding="utf-8")
    return target_path


def write_with_fallback(directory):
    """Write to ``directory``, falling back to the working directory.

    Some runners mount the preferred output location as read-only, so any
    OSError from the first attempt sends the file to the current folder
    instead of letting the whole run fail.
    """
    try:
        return write_entry_file(directory)
    except OSError:
        return write_entry_file(Path.cwd())


def check_entry_length(text):
    """Assert that ``text`` satisfies the contest's 1-to-140 character rule."""
    assert 1 <= len(text) <= 140, (
        f"entry must be 1 to 140 characters, got {len(text)}"
    )


def main():
    """Check the length rule, save the entry, print it, and report success."""
    check_entry_length(ENTRY_TEXT)
    output_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    write_with_fallback(output_dir)
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

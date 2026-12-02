"""Name the Final Boss — entry writer.

Writes the boss name "The Remaining God" to entry.txt in the output
directory. The competition rules require the program to write one text
to /output/entry.txt; the file must be UTF-8 text of 1 to 60 characters,
and it is judged exactly as written, so the name is written with no
trailing newline and nothing else.

Standard library only. Deterministic: no clock, no randomness, no
network. The output directory defaults to /output and may be overridden
with the MAKEFUN_OUTPUT_DIR environment variable (used only for local
testing); the grader runs with the default.
"""

import os

# The entry: an original final-boss name, 3 words, 17 characters.
ENTRY_TEXT = "The Remaining God"

OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def output_directory() -> str:
    """Return the directory the entry file is written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_entry(text: str) -> None:
    """Check the entry against the gate: 1-60 chars, not only whitespace.

    The entry is judged exactly as written, so it must also be a single
    line of encodable UTF-8: a newline or a character UTF-8 cannot encode
    would change what the judge sees.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 60:
        raise ValueError("entry must be 1 to 60 characters long")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises UnicodeEncodeError on unencodable text


def build_output_path(directory: str) -> str:
    """Return the full path of the entry file inside ``directory``."""
    return os.path.join(directory, OUTPUT_FILENAME)


def write_entry(directory: str) -> str:
    """Write the entry text to entry.txt in ``directory`` and return its path."""
    validate_entry(ENTRY_TEXT)
    os.makedirs(directory, exist_ok=True)
    path = build_output_path(directory)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(path, OUTPUT_MODE)
    return path


def main() -> None:
    path = write_entry(output_directory())
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()

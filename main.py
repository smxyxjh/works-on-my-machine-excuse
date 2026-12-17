"""One-line entry: the classic works-on-my-machine defence.

This module holds the finished sentence as a constant, checks that it
still obeys the entry rules (a single line of 1-280 characters), writes
it to the expected output location, and echoes it to stdout so a human
running the script can see exactly what was submitted.
"""

from pathlib import Path

# The entry text itself. Keep this verbatim: punctuation and spacing
# are part of the joke's timing, so do not "tidy" it up.
LINE = (
    "It works on my machine: the only computer with my exact dependencies, "
    "my undocumented settings, and a legally binding promise not to ask questions."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 280


def validate_line(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the one-line rules.

    Raises:
        ValueError: if the text is empty, longer than 280 characters,
            or contains a line break anywhere inside it.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line without line breaks")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(line)}"
        )
    return line


def write_entry(line: str, destination: Path = OUTPUT_PATH) -> Path:
    """Write the validated entry to ``destination`` and return the path."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    return destination


def main() -> None:
    """Validate the entry, persist it, and print it for confirmation."""
    entry = validate_line(LINE)
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()

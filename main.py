"""One-line entry: the works-on-my-machine confession."""

from pathlib import Path

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")
LINE = (
    "It works on my machine: the only computer with my exact dependencies, "
    "my undocumented settings, and a legally binding promise not to ask "
    "questions."
)


def check(text: str) -> str:
    assert text == text.strip() and "\n" not in text, "entry must be one clean line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    return text


def main() -> None:
    entry = check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()

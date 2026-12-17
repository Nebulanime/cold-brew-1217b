"""Write the make.fun cold brew concentrate entry to /output/entry.txt.

Standard library only, deterministic output: a single line, no trailing
newline, at most 180 characters. The entry is stored once as a literal so
the file written to /output is byte-identical to the judged text.
"""

import os

# Judged entry text: max 180 chars, single line, plain English.
ENTRY = "100g coarse coffee (breadcrumb size) + 700g cold water (1:7) in 1L jar; stir 30s, cover, steep 18h at room temp; strain, never squeeze; dilute 1:1. Secret: squeezing = bitterness."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 180


def validate(entry: str) -> None:
    """Raise ValueError unless ``entry`` is non-empty, one line, <= 180 chars."""
    if not entry:
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Create the output directory and write ``entry`` verbatim (no newline)."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()

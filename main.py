"""A commit message about production failing as the workweek begins.
The joke ties a quiet weekend to the first person signing in.
This entry produces the same short message on every run."""
"""Monday Morning Commit Message entry for make.fun.

Writes one single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.
"""

from pathlib import Path

ENTRY = "fix: prod survived the whole weekend untouched and broke 40 seconds after the first Monday login"


def validate():
    if not ENTRY.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("Entry must be between 1 and 200 characters long.")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single sentence with no newline.")
    if sum(ENTRY.count(mark) for mark in ".!?") > 1:
        raise ValueError("Entry must contain at most one sentence-terminating mark (.!?).")
    if not ENTRY.startswith("fix:"):
        raise ValueError('Entry must start with "fix:".')


def main():
    validate()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print("Wrote /output/entry.txt")


if __name__ == "__main__":
    main()
# Deterministic: every run writes the same 96 characters.
# This program outputs a single predetermined message.

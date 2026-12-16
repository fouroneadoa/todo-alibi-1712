import os
import sys

ENTRY = "That 2024 TODO is load-bearing: remove it and 3 services, 2 interns and my confidence all need a migration plan."
MAX_CHARS = 200


def validate_length(text):
    if len(text) != 112:
        raise ValueError(f"entry must be 112 characters, got {len(text)}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside gate 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def validate_one_line(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line with no newline")
    if text != text.strip():
        raise ValueError("entry must have no leading or trailing whitespace")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    validate_length(ENTRY)
    validate_one_line(ENTRY)
    assert len(ENTRY) == 112, len(ENTRY)
    assert len(ENTRY) <= MAX_CHARS
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

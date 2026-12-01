"""Entry for make.fun: writes the approved one-word line to entry.txt.

The whole entry is a single word for Monday — the snooze button,
given the last word. Standard library only.
"""
import os

MAX_CHARS = 16

TEXT = "Snooze."


def get_text():
    return TEXT


def validate(text):
    """The gate wants 1..MAX_CHARS characters and not only white space."""
    if not text.strip() or len(text) > MAX_CHARS:
        raise ValueError("entry text must be non-empty and within the char cap")
    return text


def main():
    text = validate(get_text())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

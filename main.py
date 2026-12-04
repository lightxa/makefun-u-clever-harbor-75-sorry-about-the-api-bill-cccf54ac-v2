"""Sorry About the API Bill.

A tiny make.fun entry that writes one apology for the API bill:
the bill charges rent for every retry, the retries have run since
midnight, and the eviction notice is pending.

Pure Python 3.13 standard library only. Deterministic, no network.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Your API bill arrived. It charges rent for every retry, "
    "and I have been retrying since midnight. Eviction notice pending."
)

MAX_CHARS = 140
MAX_WORDS = 20


def check_gate(text):
    """Check the entry against the competition gate.

    Returns a list of problems; an empty list means the text passes.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8")
    if not text.strip():
        problems.append("entry is blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, must be 1 to %d" % (len(text), MAX_CHARS)
        )
    if len(text.split()) > MAX_WORDS:
        problems.append(
            "entry is %d words, at most %d allowed"
            % (len(text.split()), MAX_WORDS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    return problems


def resolve_output_dir():
    """Resolve the output directory from the environment."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(raw)


def write_entry(output_dir, text=ENTRY_TEXT):
    """Self-check the gate, then write the entry to entry.txt."""
    problems = check_gate(text)
    if problems:
        raise ValueError("entry failed the gate: " + "; ".join(problems))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main(argv=None):
    """Write the entry and print a short summary."""
    output_dir = resolve_output_dir()
    target = write_entry(output_dir)
    chars = len(ENTRY_TEXT)
    words = len(ENTRY_TEXT.split())
    print("Wrote %s (%d characters, %d words)" % (target, chars, words))
    return 0


if __name__ == "__main__":
    sys.exit(main())

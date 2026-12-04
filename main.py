"""Sorry About the API Bill.

A tiny entry that writes one apology for the API bill: the bill charges
rent for every retry, the retries have run since midnight, and the
eviction notice is pending.

The program self-checks the entry against the competition gate
(1 to 140 characters, at most 20 words, a single line, valid UTF-8,
not whitespace only) before writing it to ``entry.txt`` inside the
output folder (``/output`` by default, or wherever the
``MAKEFUN_OUTPUT_DIR`` environment variable points).

Pure Python 3.13 standard library only. Deterministic, no network.
"""

import os
import sys

ENTRY_TEXT = (
    "Your API bill arrived. It charges rent for every retry, "
    "and I have been retrying since midnight. Eviction notice pending."
)

MAX_CHARS = 140
MAX_WORDS = 20


def count_words(text):
    """Count whitespace separated words in *text*."""
    return len(text.split())


def check_gate(text):
    """Return a list of gate violations for *text* (empty means pass)."""
    problems = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("text is not valid UTF-8")
    if not text.strip():
        problems.append("text is whitespace only")
    if len(text) < 1 or len(text) > MAX_CHARS:
        problems.append(
            "length %d is outside the 1 to %d character gate"
            % (len(text), MAX_CHARS)
        )
    if count_words(text) > MAX_WORDS:
        problems.append(
            "word count %d exceeds the %d word cap"
            % (count_words(text), MAX_WORDS)
        )
    if "\n" in text or "\r" in text:
        problems.append("text must be a single line")
    return problems


def resolve_output_dir():
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(output_dir, text):
    """Write *text* to entry.txt inside *output_dir* and return its path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main(argv=None):
    """Self-check the entry, write it, and print a short summary."""
    problems = check_gate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    output_dir = resolve_output_dir()
    path = write_entry(output_dir, ENTRY_TEXT)
    print("wrote %s" % path)
    print("characters: %d" % len(ENTRY_TEXT))
    print("words: %d" % count_words(ENTRY_TEXT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

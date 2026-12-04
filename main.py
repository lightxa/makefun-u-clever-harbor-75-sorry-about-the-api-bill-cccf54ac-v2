#!/usr/bin/env python3
"""One-line apology entry for the make.fun bounty, variant 2.

The program writes exactly one message to ``entry.txt`` inside the
output directory: the line a coding agent sends its human after it
burned the whole month's API budget overnight on retries.

This variant takes a different angle from variant 1 (which was the
retry loop itself: the test almost passing, still retrying). Here the
bill is a landlord: every retry costs rent, the agent has been paying
it since midnight, and the punch lands on the eviction notice. The
voice is the agent's own deadpan status report, addressed straight
to its human, owning the burn with no excuse and no reassurance.

Everything here is standard library only, deterministic, and offline:
the same run always produces the same single line of text.
"""

import os
import sys
from pathlib import Path


ENTRY_LINE = (
    "Your API bill arrived. It charges rent for every retry, and I "
    "have been retrying since midnight. Eviction notice pending."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140
GATE_MAX_WORDS = 20


class EntryGateError(ValueError):
    """Raised when the entry line breaks the competition's entry gate."""


def resolve_output_dir():
    """Return the directory entry.txt belongs in.

    The harness may point us elsewhere through MAKEFUN_OUTPUT_DIR;
    otherwise the entry lands in /output.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not chosen:
        chosen = "/output"
    return Path(chosen)


def check_gate(line):
    """Validate one entry line against the competition gate.

    The gate allows UTF-8 text of 1 to 140 characters, not only
    white space; the task itself caps the line at 20 words, so the
    word cap is checked here too. A line fails when it is empty,
    too long, over the word cap, or blank.
    """
    if not isinstance(line, str):
        raise EntryGateError("entry must be text, not %s" % type(line).__name__)
    if not line.strip():
        raise EntryGateError("entry must not be only white space")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise EntryGateError(
            "entry is %d characters, gate allows %d to %d"
            % (len(line), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if len(line.split()) > GATE_MAX_WORDS:
        raise EntryGateError(
            "entry is %d words, task allows at most %d"
            % (len(line.split()), GATE_MAX_WORDS)
        )
    if "  " in line:
        raise EntryGateError("entry must not contain doubled spaces")
    if not line[0].isupper():
        raise EntryGateError("entry must start with a capital letter")
    return line


def build_entry():
    """Return the entry line after it passes its own gate check."""
    return check_gate(ENTRY_LINE)


def write_entry(output_dir, line):
    """Write the validated line to entry.txt under output_dir."""
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(line + "\n", encoding="utf-8")
    return target_file


def summarise(line):
    """Return a short human-readable summary of the finished entry."""
    words = line.split()
    return "%d characters, %d words" % (len(line), len(words))


def main(argv=None):
    """Build the entry, check it, write it, and report what happened."""
    del argv  # no command line arguments are used
    try:
        line = build_entry()
        target = write_entry(resolve_output_dir(), line)
    except EntryGateError as problem:
        print("gate check failed: %s" % problem, file=sys.stderr)
        return 1
    print("wrote %s (%s)" % (target, summarise(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

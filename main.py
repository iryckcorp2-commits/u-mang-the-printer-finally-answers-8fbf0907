#!/usr/bin/env python3
"""The Printer Finally Answers — entry program.

The office printer finally speaks. After 47,203 pages of silent service,
one paper jam becomes the moment someone actually notices the machine.

This program writes exactly one line to entry.txt: the printer's comeback,
in the first person. The voice is weary, literal, and faintly
passive-aggressive. It flips the jam into the one moment anyone actually
noticed the machine was there at all.

The line is 97 characters long, which sits inside the competition's
1-240 character gate. It is plain UTF-8 text, not only whitespace, and it
is written verbatim to the output file with no trailing newline added.

Run it with:

    python3 main.py

It writes to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt
when the variable is not set.
"""

import os
import sys


# The entry line. Do not change the wording: the voice, the page count,
# and the 97-character length are the entry.
LINE = "You call it a paper jam. I call it the first time in 47,203 pages that anyone noticed I was here."

# Competition gate for the entry line, in UTF-8 characters.
GATE_MIN = 1
GATE_MAX = 240

# Where the output file goes when MAKEFUN_OUTPUT_DIR is not set.
DEFAULT_OUTPUT_DIR = "/output"

# Name of the file the line is written to.
OUTPUT_FILENAME = "entry.txt"


def line_length(line):
    """Return the number of characters in the line.

    The gate counts characters, not bytes, so a plain len() is the
    right measure for this UTF-8 text.
    """
    return len(line)


def line_is_acceptable(line):
    """Check the line against the competition gate.

    Returns a list of problems found. An empty list means the line
    is acceptable: between GATE_MIN and GATE_MAX characters long,
    and not only whitespace.
    """
    problems = []
    size = line_length(line)
    if size < GATE_MIN:
        problems.append("line is too short: %d chars" % size)
    if size > GATE_MAX:
        problems.append("line is too long: %d chars" % size)
    if not line.strip():
        problems.append("line must not be only whitespace")
    return problems


def gate_description():
    """Return a human-readable description of the entry gate.

    The gate is a plain character count on the line: it must hold
    between GATE_MIN and GATE_MAX characters and must not be only
    whitespace. The description names both bounds so a reader can
    see at a glance why a line passes or fails.
    """
    return (
        "entry line must be %d-%d characters, not only whitespace"
        % (GATE_MIN, GATE_MAX)
    )


def describe_entry(line):
    """Return a one-line summary of the entry for logging.

    The summary names the character count and the gate, which is
    the information that matters when checking the output.
    """
    return "entry: %d chars (%s)" % (line_length(line), gate_description())


def check_line_or_exit(line):
    """Validate the line and stop with a clear error if it fails.

    The gate is checked before anything is written, so a bad line
    never produces a partial or empty output file.
    """
    problems = line_is_acceptable(line)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        sys.exit(1)


def resolve_output_dir():
    """Decide where entry.txt will be written.

    The MAKEFUN_OUTPUT_DIR environment variable wins when it is set
    to a non-empty value. Otherwise the default output directory is
    used. The directory is created if it does not exist yet.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    out_dir = chosen.strip() if chosen else DEFAULT_OUTPUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    return out_dir


def build_output_path(out_dir):
    """Join the output directory and the output filename."""
    return os.path.join(out_dir, OUTPUT_FILENAME)


def write_line(path, line):
    """Write the line verbatim to the given path as UTF-8 text.

    The file is opened for writing, which creates it or replaces
    any previous content, and the line is written exactly as-is.
    No trailing newline is added: the line itself is the entry.
    """
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def verify_written(path, line):
    """Read the file back and confirm it holds exactly the line.

    A mismatch means the write did not land as intended, so the
    program stops with an error instead of reporting success.
    """
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        print("error: entry.txt does not match the line", file=sys.stderr)
        sys.exit(1)
    return True


def report_written(path, line):
    """Print a short confirmation that the entry was written."""
    print("Wrote %d chars to %s" % (line_length(line), path))


def main():
    """Validate the line, then write it to entry.txt."""
    check_line_or_exit(LINE)
    print(describe_entry(LINE))
    out_dir = resolve_output_dir()
    path = build_output_path(out_dir)
    write_line(path, LINE)
    verify_written(path, LINE)
    report_written(path, LINE)


if __name__ == "__main__":
    main()

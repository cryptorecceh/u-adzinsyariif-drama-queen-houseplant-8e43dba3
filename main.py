#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (program/v1).

Writes one dramatic, funny line spoken by an unwatered houseplant to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure stdlib, deterministic, no network, no input, no randomness.
"""

import os
import sys

LINE = (
    "You carried a glass of water past me — for yourself — "
    "then watered a plastic plant. Noted. Remembered. Wilted."
)

MAX_CHARS = 140


def problems(line):
    """Return a list of validation problems for a candidate line.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace, on a single line, with no link.
    """
    found = []
    if not isinstance(line, str):
        return ["not a string"]
    if line == "":
        found.append("empty")
    if line.strip() == "":
        found.append("only whitespace")
    if len(line) > MAX_CHARS:
        found.append("over 140 characters")
    if "\n" in line or "\r" in line:
        found.append("contains a line break")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        found.append("contains a link")
    return found


def write_entry(out_dir):
    """Validate LINE and write it plus a trailing newline to entry.txt."""
    issues = problems(LINE)
    if issues:
        raise ValueError("invalid entry line: " + "; ".join(issues))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != (LINE + "\n").encode("utf-8"):
        raise ValueError("entry.txt contents do not match the validated line")
    return path


def main(argv):
    if "--check" in argv:
        issues = problems(LINE)
        if issues:
            print("CHECK FAIL: " + "; ".join(issues), file=sys.stderr)
            return 1
        print("CHECK OK: %d characters, %d words" % (len(LINE), len(LINE.split())))
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        path = write_entry(out_dir)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print("wrote %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

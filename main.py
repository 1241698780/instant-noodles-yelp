#!/usr/bin/env python3
"""Write the instant-noodles Yelp review to entry.txt.

The output directory comes from MAKEFUN_OUTPUT_DIR, falling back to /output.
The repository is never used as an output location in the default path.
"""

import os
import sys

LINE = (
    "Two stars. Third packet this week, boiled at 2:18 a.m., Tuesday's "
    "unwashed mug still on the desk, deadline at nine — I'm the only thing in "
    "this apartment you've finished on time."
)

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 199


def get_output_path() -> str:
    """Return the path to entry.txt under the configured output directory."""
    output_dir = os.environ.get(OUTPUT_DIR_ENV) or DEFAULT_OUTPUT_DIR
    return os.path.join(output_dir, OUTPUT_FILENAME)


def write_entry() -> str:
    """Write LINE plus a newline to entry.txt and return its path."""
    path = get_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    os.chmod(path, 0o644)
    return path


def check_entry() -> int:
    """Validate the line and confirm the output file matches it exactly."""
    errors = []

    length = len(LINE)
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        errors.append(
            f"LINE must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {length}"
        )
    if "\n" in LINE or "\r" in LINE:
        errors.append("LINE must be a single line without newline characters")

    path = get_output_path()
    expected = (LINE + "\n").encode("utf-8")
    try:
        with open(path, "rb") as handle:
            actual = handle.read()
    except FileNotFoundError:
        errors.append(f"output file not found: {path}")
    except OSError as exc:
        errors.append(f"could not read {path}: {exc}")
    else:
        if actual != expected:
            errors.append(
                f"output file does not match LINE: {path} "
                f"({len(actual)} bytes on disk, {len(expected)} expected)"
            )

    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1

    print(f"OK: {length} characters, {path} matches LINE")
    return 0


def main() -> int:
    args = sys.argv[1:]
    if args == ["--check"]:
        return check_entry()
    if args:
        print("usage: main.py [--check]", file=sys.stderr)
        return 2

    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Entry for the funniest text your dog would send you."""

import os
from pathlib import Path

ENTRY = "this took me 3 hours to type with my nose. bring chicken."


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if raw:
        return Path(raw).expanduser().resolve()
    return Path.cwd()


def write_entry(directory):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
        handle.write("\n")
    return target


def main():
    write_entry(output_dir())


if __name__ == "__main__":
    main()

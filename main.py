"""Missed the 9 AM Call — one-line excuse entry.

Writes a single excuse line to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable, e.g. locally).
The competition gate accepts UTF-8 text of 1 to 120 characters.
The line dodges the usual alarm-clock and traffic excuses: a tiny
8:57 bin run, slippers, a locked door, and a borrowed ladder say
exactly why 9:00 happened without me — and why I am sorry.
"""

import os

ENTRY = (
    "Sorry — I took the bins out at 8:57, locked myself out in "
    "slippers, and borrowed a neighbor's ladder to climb back in."
)


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-empty line")
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()

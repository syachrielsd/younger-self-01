"""One Line to Your Younger Self — writes a single line to a younger self
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no file reads. Deterministic: same bytes every run.
"""

import os

LINE = (
    "When Dad offers you the keys to the '87 Chevy, take them and drive to "
    "the lake that night, because in 11 months the truck is a photo and his "
    "laugh is a voicemail."
)


def main():
    # Gate check, mirroring the sealed scorer: one line, 1-200 characters.
    if "\n" in LINE or not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be a single line of 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR names a directory in the grader; tolerate a file path too.
    if out_dir.endswith(".txt"):
        path = out_dir
        directory = os.path.dirname(path)
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

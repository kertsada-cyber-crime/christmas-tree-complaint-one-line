"""One-line entry: The Christmas Tree's Complaint on Christmas Morning.

Writes exactly one line (128 characters) to /output/entry.txt.
Stdlib only. No extra characters, no trailing newline.
"""

import os
import sys

LINE = (
    "I held the star straight all night while everyone slept, "
    "and at 6 a.m. the kids ran past me to thank a man who wasn't even here."
)


def main(argv):
    output = os.environ.get("OUTPUT_PATH")
    if not output and len(argv) > 1:
        output = argv[1]
    if not output:
        output = "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    if len(LINE) != 128:
        raise SystemExit(
            "entry length is %d characters, expected 128" % len(LINE)
        )
    with open(output, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

"""Barnaby, described in a single line.

Produces one 150-character line about Barnaby, a cat who wakes his human
by pressing a damp claw into a tear duct while purring at chainsaw
frequency, and writes that line to entry.txt in the output directory.

Standard library only, no network access, and fully deterministic: every
run writes the identical line.
"""

import os

# One line, 150 characters. Barnaby's signature wake-up ritual: a single
# damp claw in a tear duct, delivered while purring like a chainsaw.
LINE = (
    "Barnaby's preferred method of waking me is delicately inserting "
    "one damp claw directly into my tear duct while purring at the "
    "frequency of a chainsaw."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exactly the line, no trailing newline, so the gate counts
    # precisely 150 characters of UTF-8 text on a single line.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

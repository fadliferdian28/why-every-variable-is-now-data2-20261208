"""Write the entry line for the data2 one-liner bounty.

The program writes one line to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output): the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2.
"""

import os

ENTRY = (
    "I renamed every variable to data2 because the style guide only asks "
    "for descriptive names, and data2 is perfectly descriptive: "
    "everything in here is data, too."
)


def main():
    # The gate reads exactly one file, entry.txt, of 1 to 200 characters.
    # Keep the write direct: no temp file, no staging, no extra output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

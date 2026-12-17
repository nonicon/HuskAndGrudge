"""Husk and Grudge: one text message from a houseplant left unwatered for a week.

Writes the single complaint line to entry.txt in the output directory
($OUTPUT_DIR when set, otherwise /output), as the competition requires.
Only the standard library is used, and nothing touches the network.
"""

import os

LINE = "Day 7, no water: I'm 90% husk, 10% grudge, and the grudge is photosynthesizing."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents, never the directory itself: in the grader
    # the output directory is a mount point and removing it would fail.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

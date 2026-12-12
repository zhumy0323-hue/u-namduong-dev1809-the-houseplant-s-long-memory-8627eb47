"""The Houseplant's Long Memory -- entry program.

Writes one line: the note a neglected houseplant leaves for the
person who forgot to water it. Polite on the surface, cutting
underneath, one concrete detail of plant life, no self-explanation.
"""

import os

NOTE = (
    "Please, take your time \u2014 my leaves have only been drooping "
    "toward the floor for a fortnight now."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    # Best-effort local copy for debugging; never fail the run over it.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(NOTE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

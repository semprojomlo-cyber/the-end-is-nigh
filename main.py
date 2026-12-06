"""The End Is Nigh entry for make.fun.

Running this program writes my one-line doomsday prediction —
the day the world ends, with a funny reason — into
/output/entry.txt.
"""

import os

TEXT = "The world ends on a Monday — specifically the first one after a long weekend — because even the apocalypse refuses to deploy on a Friday and ruin everyone's plans."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()

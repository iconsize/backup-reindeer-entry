# Naming Santa's backup reindeer, dressed since October.
# Subzero waits by the sleigh for a sick call.
import os
from pathlib import Path

# One naming line, 130 of 160 characters.
TEXT = (
    "Subzero the Substitute: he only flies when someone calls "
    "in sick, and he has been dressed and waiting by the sleigh "
    "since October."
)


def deliver() -> Path:
    # OUTPUT_DIR lets a local test redirect the name elsewhere.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    # Returning the path makes the __main__ printout useful in logs.
    return target


if __name__ == "__main__":
    # Deliver the reindeer's name and say where it landed.
    print(deliver())

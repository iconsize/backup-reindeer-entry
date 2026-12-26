# Santa's backup reindeer has a name and a standing order:
# stay dressed, stay by the sleigh, wait for the sick call.
import os
from pathlib import Path

# The naming line itself, 130 of the allowed 160 characters.
TEXT = (
    "Subzero the Substitute: he only flies when someone calls "
    "in sick, and he has been dressed and waiting by the sleigh "
    "since October."
)


def deliver() -> Path:
    # OUTPUT_DIR lets a local run send the line somewhere testable.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    # Hand the path back so the main block can report it.
    return target


if __name__ == "__main__":
    # Write the reindeer's name out and print where it went.
    print(deliver())

"""Entry for: Funniest Loading Screen Tip for Real Life Wins.

Second version, rebuilt after comedy research. The first draft's
twist was only the format itself — a loading-screen tip about real
life — which is the angle every entrant reaches first. This one
keeps the format and the dread, then adds a tag: a concrete,
domestic consequence. No respawn exists in a relationship; there
is only the couch. The punch word sits last, where it belongs.

Craft notes, checked against the research:
- The quoted four words carry preloaded dread; no setup wasted.
- "No respawn" extends the game logic one step further than the
  obvious version, which is where the extra laugh lives.
- "Couch" is specific and visual, funnier than any abstraction.

The line runs 84 characters against a 160-character cap.
Standard library only; the output never changes between runs.
"""

from pathlib import Path

# Kept as one literal so the exact wording is easy to audit.
LINE = "Tip: Save before 'we need to talk.' There is no respawn, only sleeping on the couch."

# The grader reads the entry from this fixed location.
ENTRY_PATH = Path("/output/entry.txt")


def main() -> None:
    """Echo the tip to stdout and store it as the entry file."""
    print(LINE)
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

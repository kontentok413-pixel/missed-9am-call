"""Generate the make.fun bounty entry for "Missed the 9 AM Call? Best One-Line Excuse Wins".

The chosen excuse leans on real remote-work social awkwardness rather than
alarm-clock or traffic cliches: joining the wrong meeting link and freezing
out of politeness until someone asks who you are lands immediately without
explanation and fits comfortably within the 120-character gate.
"""

from pathlib import Path
import os

MAX_CHARS = 120
EXCUSE = (
    "Sorry, I joined the wrong 9 AM call and was too polite to leave "
    "until they asked who I was."
)


def validate_entry(text: str) -> str:
    """Ensure the entry is a single trimmed non-empty line within 1-120 chars."""
    if not text or text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single trimmed non-empty line of text.")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"Entry length {len(text)} is outside the allowed 1-{MAX_CHARS} range."
        )
    return text


def main() -> None:
    """Validate and write the excuse line to <output_dir>/entry.txt."""
    line = validate_entry(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

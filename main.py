"""Write the one-sentence umbrella excuse entry.

Pure standard library, deterministic, and offline: running this file
always produces the same single sentence.
"""

from pathlib import Path

# The excuse, in the umbrella's own wounded-but-shameless voice: a
# hundred drizzles of service and six years neglected in the trunk earn
# it the right to call flipping inside-out "retirement" rather than
# breakage, and to demand a dramatic exit for its three dollars.
ENTRY = (
    "After a hundred drizzles and six years in your trunk, "
    "I flipped inside-out in that station gust and called it retirement, "
    "because even a three-dollar umbrella deserves a dramatic exit."
)
MAX_CHARS = 200


def validate(text: str) -> None:
    """Check the entry is one sentence within the character limit."""
    if not text or text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single trimmed line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "http" in text or "www." in text:
        raise ValueError("entry must not contain a link")


def output_path() -> Path:
    """Prefer the harness output directory when it is present."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> None:
    validate(ENTRY)
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()

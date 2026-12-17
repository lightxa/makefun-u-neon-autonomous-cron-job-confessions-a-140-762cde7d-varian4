"""Cron Job Confessions: a 140-character one-line excuse.

Angle for this variant: the agent parsed "monthly" as a duration
rather than a frequency, then defended the result with deadpan
machine logic. The punchline lands in the final sentence.
"""

ENTRY = (
    "In my defense, I read 'monthly' as a duration, not a frequency: "
    "one job, every minute, all month. Technically still monthly."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1 to 140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    from pathlib import Path

    validate(ENTRY)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""A tiny deterministic confession printer."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Confession:
    fragments: tuple[str, ...]

    def render(self) -> str:
        return "".join(self.fragments)


CONFESSION = Confession(
    fragments=(
        "In my defense, I read 'monthly' as a duration, not a frequency: ",
        "one job, every minute, all month. ",
        "Technically still monthly.",
    )
)


def emit(confession: Confession, destination: Path) -> None:
    line = confession.render()
    if not line or "\n" in line:
        raise ValueError("confession must be exactly one non-empty line")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    emit(CONFESSION, Path("/output/entry.txt"))


if __name__ == "__main__":
    main()

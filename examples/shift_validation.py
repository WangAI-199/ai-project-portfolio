"""Illustrative shift validation using fictional data and no dependencies."""

from collections.abc import Sequence


def night_to_day_conflicts(shifts: Sequence[str]) -> list[int]:
    """Return zero-based day indices that follow a night shift illegally."""
    return [
        day
        for day, (previous, current) in enumerate(zip(shifts, shifts[1:]), start=1)
        if previous == "night" and current == "day"
    ]


if __name__ == "__main__":
    assert night_to_day_conflicts(["night", "day", "rest", "night"]) == [1]
    assert night_to_day_conflicts(["night", "rest", "day"]) == []
    assert night_to_day_conflicts([]) == []
    print("Demo checks passed")

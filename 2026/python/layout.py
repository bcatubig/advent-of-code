"""Day numbering and file naming. Shared by new.py and run.py."""

import argparse
from pathlib import Path

ROOT = Path(__file__).parent
LAST_DAY = 25


def day_number(value: str) -> int:
    """Parse a command-line day, rejecting anything outside 1 to LAST_DAY."""
    day = int(value)
    if not 1 <= day <= LAST_DAY:
        raise argparse.ArgumentTypeError(f"must be between 1 and {LAST_DAY}")
    return day


def module_name(day: int) -> str:
    return f"day{day:02d}"


def solution_path(root: Path, day: int) -> Path:
    return root / f"{module_name(day)}.py"


def tests_path(root: Path, day: int) -> Path:
    return root / f"test_{module_name(day)}.py"


def inputs_dir(root: Path) -> Path:
    return root / "inputs"


def input_path(root: Path, day: int) -> Path:
    return inputs_dir(root) / f"{module_name(day)}.txt"


def existing_days(root: Path) -> list[int]:
    return sorted(int(path.stem[3:]) for path in root.glob("day[0-9][0-9].py"))

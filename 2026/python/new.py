"""Create the solution and test files for a day."""

import argparse
import sys
from pathlib import Path

import layout

SOLUTION = """\
def part1(text: str) -> int:
    raise NotImplementedError


def part2(text: str) -> int:
    raise NotImplementedError
"""

# part2_locked is a fixture in conftest.py that skips the test.
TEST = '''\
from {name} import part1, part2

EXAMPLE = """\\
"""


def test_part1():
    assert part1(EXAMPLE) == ...


def test_part2(part2_locked):
    assert part2(EXAMPLE) == ...
'''


def main(argv: list[str], root: Path = layout.ROOT) -> int:
    parser = argparse.ArgumentParser(
        description="Create the solution and test files for a day."
    )
    parser.add_argument(
        "day",
        nargs="?",
        type=layout.day_number,
        help=f"day to create, 1 to {layout.LAST_DAY} "
        "(default: the day after the latest)",
    )
    day = parser.parse_args(argv).day
    if day is None:
        day = max(layout.existing_days(root), default=0) + 1
        if day > layout.LAST_DAY:
            print(
                f"day {layout.LAST_DAY} is the last day; nothing created",
                file=sys.stderr,
            )
            return 1

    files = {
        layout.solution_path(root, day): SOLUTION,
        layout.tests_path(root, day): TEST.format(name=layout.module_name(day)),
    }

    for path in files:
        if path.exists():
            print(f"{path.name} already exists; nothing created", file=sys.stderr)
            return 1

    for path, content in files.items():
        path.write_text(content)
        print(f"created {path.name}")
    layout.inputs_dir(root).mkdir(exist_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Print both answers for a day, using the real input from inputs/."""

import argparse
import importlib.util
import sys
import time
from pathlib import Path

import layout


def load_solution(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(argv: list[str], root: Path = layout.ROOT) -> int:
    parser = argparse.ArgumentParser(
        description="Print both answers for a day, using its real input."
    )
    parser.add_argument(
        "day",
        nargs="?",
        type=layout.day_number,
        help=f"day to run, 1 to {layout.LAST_DAY} (default: the latest day)",
    )
    day = parser.parse_args(argv).day

    if day is None:
        days = layout.existing_days(root)
        if not days:
            print("no days yet; create one with new.py", file=sys.stderr)
            return 1
        day = days[-1]

    solution_path = layout.solution_path(root, day)
    if not solution_path.exists():
        print(
            f"{solution_path.name} does not exist; create it with new.py",
            file=sys.stderr,
        )
        return 1

    input_path = layout.input_path(root, day)
    if not input_path.exists():
        print(f"no input: paste your puzzle input into {input_path}", file=sys.stderr)
        return 1

    solution = load_solution(solution_path)
    text = input_path.read_text()

    print(f"Day {day}")
    for number, part in enumerate((solution.part1, solution.part2), start=1):
        start = time.perf_counter()
        try:
            answer = part(text)
        except NotImplementedError:
            print(f"  part {number}: not implemented")
        else:
            elapsed_ms = (time.perf_counter() - start) * 1000
            print(f"  part {number}: {answer}    ({elapsed_ms:.1f} ms)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

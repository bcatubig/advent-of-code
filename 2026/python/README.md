# 2026 in Python

Solutions use Python 3.15 and the standard library, managed with [uv](https://docs.astral.sh/uv/).
Run every command from this directory.

## Solving a day

1. Create the day with `uv run new.py`.
   It writes `dayNN.py` and `test_dayNN.py` for the day after the latest one.
   Pass a number to pick a day, as in `uv run new.py 8`.
2. Paste your puzzle input into `inputs/dayNN.txt`.
   Git ignores that directory.
3. Paste the example from the puzzle into `EXAMPLE` in the test file, and replace `...` with the expected answer.
4. Write `part1` until `uv run pytest test_dayNN.py` passes.
5. Print the answer to submit with `uv run run.py`.
6. When part 2 unlocks, remove the `part2_locked` argument from `test_part2` and repeat steps 3 to 5.

## Commands

| Command                       | What it does                                           |
| ----------------------------- | ------------------------------------------------------ |
| `uv run new.py [day]`         | Create a day (default: the day after the latest)       |
| `uv run run.py [day]`         | Print both answers with timings (default: latest day)  |
| `uv run pytest`               | Run every test                                         |
| `uv run pytest test_day08.py` | Run one day's tests                                    |
| `uv run ruff format .`        | Format the code                                        |
| `uv run ruff check .`         | Lint the code                                          |

## Conventions

- Each day exposes `part1(text)` and `part2(text)`.
  They take the raw puzzle text and return the answer, and they never read files.
- Tests assert only the examples from the puzzle text, written as inline strings.
- A new `test_part2` starts skipped, because the puzzle hides part 2 until part 1 is solved.
  The `part2_locked` argument does the skipping, and it is a fixture in `conftest.py`.
- Real puzzle inputs stay out of git.
- `layout.py` holds the day numbering and file naming that `new.py` and `run.py` share.

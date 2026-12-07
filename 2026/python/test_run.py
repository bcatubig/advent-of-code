import re

import pytest

import new
import run

ADDS_ONE_AND_TWO = """\
def part1(text):
    return int(text) + 1


def part2(text):
    return int(text) + 2
"""


def write_day(root, day, source, puzzle_input=None):
    name = f"day{day:02d}"
    (root / f"{name}.py").write_text(source)
    if puzzle_input is not None:
        (root / "inputs").mkdir(exist_ok=True)
        (root / "inputs" / f"{name}.txt").write_text(puzzle_input)


def test_prints_both_answers_for_the_given_day(tmp_path, capsys):
    write_day(tmp_path, 7, ADDS_ONE_AND_TWO, puzzle_input="40\n")

    exit_code = run.main(["7"], root=tmp_path)

    out = capsys.readouterr().out
    assert exit_code == 0
    assert "Day 7" in out
    assert "part 1: 41" in out
    assert "part 2: 42" in out


def test_without_a_day_runs_the_latest_one(tmp_path, capsys):
    write_day(tmp_path, 1, ADDS_ONE_AND_TWO, puzzle_input="10\n")
    write_day(tmp_path, 3, ADDS_ONE_AND_TWO, puzzle_input="40\n")

    exit_code = run.main([], root=tmp_path)

    out = capsys.readouterr().out
    assert exit_code == 0
    assert "Day 3" in out
    assert "part 1: 41" in out


def test_missing_input_names_the_file_to_paste_into(tmp_path, capsys):
    write_day(tmp_path, 7, ADDS_ONE_AND_TWO)

    exit_code = run.main(["7"], root=tmp_path)

    assert exit_code == 1
    assert str(tmp_path / "inputs" / "day07.txt") in capsys.readouterr().err


def test_freshly_created_day_reports_both_parts_as_not_implemented(tmp_path, capsys):
    new.main(["7"], root=tmp_path)
    (tmp_path / "inputs" / "day07.txt").write_text("40\n")
    capsys.readouterr()

    exit_code = run.main(["7"], root=tmp_path)

    out = capsys.readouterr().out
    assert exit_code == 0
    assert "part 1: not implemented" in out
    assert "part 2: not implemented" in out


def test_prints_how_long_each_part_took(tmp_path, capsys):
    write_day(tmp_path, 7, ADDS_ONE_AND_TWO, puzzle_input="40\n")

    run.main(["7"], root=tmp_path)

    out = capsys.readouterr().out
    assert re.search(r"part 1: 41 +\(\d+\.\d ms\)", out)
    assert re.search(r"part 2: 42 +\(\d+\.\d ms\)", out)


def test_day_that_does_not_exist_points_to_new(tmp_path, capsys):
    exit_code = run.main(["7"], root=tmp_path)

    err = capsys.readouterr().err
    assert exit_code == 1
    assert "day07.py does not exist" in err
    assert "new.py" in err


def test_without_a_day_and_no_days_yet_points_to_new(tmp_path, capsys):
    exit_code = run.main([], root=tmp_path)

    err = capsys.readouterr().err
    assert exit_code == 1
    assert "no days yet" in err
    assert "new.py" in err


@pytest.mark.parametrize("day", ["0", "26", "seven"])
def test_rejects_a_day_that_is_not_1_to_25(tmp_path, day):
    with pytest.raises(SystemExit):
        run.main([day], root=tmp_path)

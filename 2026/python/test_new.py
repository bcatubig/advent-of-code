import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import new


def ruff(root, *args):
    """Run ruff from the directory that holds the day, as a real run does."""
    return subprocess.run(
        [sys.executable, "-m", "ruff", *args, "."],
        cwd=root,
        check=False,
        capture_output=True,
        text=True,
    )


def test_creates_solution_and_test_files_for_the_given_day(tmp_path):
    exit_code = new.main(["8"], root=tmp_path)

    assert exit_code == 0
    assert (tmp_path / "day08.py").is_file()
    assert (tmp_path / "test_day08.py").is_file()


def test_new_day_starts_with_part1_failing_and_part2_skipped(pytester):
    new.main(["8"], root=pytester.path)
    shutil.copy(Path(__file__).with_name("conftest.py"), pytester.path)

    # A separate process, so this day 8 cannot collide with a real
    # test_day08.py that the suite has already imported.
    result = pytester.runpytest_subprocess()

    result.assert_outcomes(failed=1, skipped=1)


def test_without_a_day_creates_the_day_after_the_latest(tmp_path):
    new.main(["1"], root=tmp_path)
    new.main(["4"], root=tmp_path)

    new.main([], root=tmp_path)

    assert (tmp_path / "day05.py").is_file()
    assert (tmp_path / "test_day05.py").is_file()


def test_without_a_day_starts_at_day_one(tmp_path):
    new.main([], root=tmp_path)

    assert (tmp_path / "day01.py").is_file()
    assert (tmp_path / "test_day01.py").is_file()


def test_refuses_to_overwrite_an_existing_day(tmp_path, capsys):
    solution = tmp_path / "day08.py"
    solution.write_text("my solution\n")

    exit_code = new.main(["8"], root=tmp_path)

    assert exit_code == 1
    assert solution.read_text() == "my solution\n"
    assert not (tmp_path / "test_day08.py").exists()
    assert "day08.py already exists" in capsys.readouterr().err


def test_reports_the_files_it_created(tmp_path, capsys):
    new.main(["8"], root=tmp_path)

    assert capsys.readouterr().out.splitlines() == [
        "created day08.py",
        "created test_day08.py",
    ]


def test_creates_the_inputs_directory_when_missing(tmp_path):
    new.main(["8"], root=tmp_path)

    assert (tmp_path / "inputs").is_dir()


@pytest.mark.parametrize("day", ["0", "26", "eight"])
def test_rejects_a_day_that_is_not_1_to_25(tmp_path, day):
    with pytest.raises(SystemExit):
        new.main([day], root=tmp_path)

    assert list(tmp_path.iterdir()) == []


def test_without_a_day_after_the_last_day_creates_nothing(tmp_path, capsys):
    new.main(["25"], root=tmp_path)
    before = sorted(tmp_path.iterdir())
    capsys.readouterr()

    exit_code = new.main([], root=tmp_path)

    assert exit_code == 1
    assert sorted(tmp_path.iterdir()) == before
    assert "day 25 is the last day" in capsys.readouterr().err


def test_new_day_passes_the_lint_and_format_checks(tmp_path):
    new.main(["8"], root=tmp_path)

    assert ruff(tmp_path, "check").returncode == 0
    assert ruff(tmp_path, "format", "--check").returncode == 0


def test_unlocking_part2_keeps_the_day_lint_clean(tmp_path):
    new.main(["8"], root=tmp_path)
    test_file = tmp_path / "test_day08.py"
    locked = test_file.read_text()
    assert "def test_part2(part2_locked):" in locked

    test_file.write_text(locked.replace("(part2_locked)", "()"))

    assert ruff(tmp_path, "check").returncode == 0
    assert ruff(tmp_path, "format", "--check").returncode == 0

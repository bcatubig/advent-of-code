import pytest

pytest_plugins = ["pytester"]


@pytest.fixture
def part2_locked():
    """Skip a day's part 2 test until the puzzle reveals part 2.

    new.py gives every new test_part2 this argument. Remove the argument to
    start running the test.
    """
    pytest.skip("part 2 is locked: remove the part2_locked argument to run it")

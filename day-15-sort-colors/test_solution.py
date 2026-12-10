import importlib.util
import pathlib
import random
import time

_spec = importlib.util.spec_from_file_location("day15", pathlib.Path(__file__).with_name("solution.py"))
sol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sol)


def run(nums):
    arr = list(nums)
    assert sol.Solution().sortColors(arr) is None  # in-place
    return arr


def test_leetcode_examples():
    assert run([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]
    assert run([2, 0, 1]) == [0, 1, 2]


def test_single_and_uniform():
    assert run([0]) == [0]
    assert run([1, 1, 1]) == [1, 1, 1]
    assert run([2, 2]) == [2, 2]


def test_already_sorted_and_reversed():
    assert run([0, 0, 1, 2, 2]) == [0, 0, 1, 2, 2]
    assert run([2, 2, 1, 0, 0]) == [0, 0, 1, 2, 2]


def test_large_is_linear_time():
    rng = random.Random(15)
    nums = [rng.randint(0, 2) for _ in range(300_000)]
    t = time.perf_counter()
    out = run(nums)
    assert time.perf_counter() - t < 2.0
    assert out == sorted(nums)


def test_random_against_sorted():
    rng = random.Random(15)
    for _ in range(3000):
        nums = [rng.randint(0, 2) for _ in range(rng.randint(1, 20))]
        assert run(nums) == sorted(nums), nums

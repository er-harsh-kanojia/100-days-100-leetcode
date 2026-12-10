import importlib.util
import pathlib
import random
import time

_spec = importlib.util.spec_from_file_location("day14", pathlib.Path(__file__).with_name("solution.py"))
sol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sol)
subarray_sum = sol.Solution().subarraySum


def brute_force(nums, k):
    return sum(1 for a in range(len(nums)) for b in range(a, len(nums)) if sum(nums[a : b + 1]) == k)


def test_leetcode_examples():
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2


def test_video_example_with_cashback():
    assert subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4


def test_single_element():
    assert subarray_sum([5], 5) == 1
    assert subarray_sum([5], 3) == 0


def test_zeros_and_k_zero():
    assert subarray_sum([0, 0, 0], 0) == 6


def test_negatives():
    assert subarray_sum([-1, -1, 1], 0) == 1
    assert subarray_sum([1, -1, 1, -1], 0) == 4


def test_large_is_linear_time():
    rng = random.Random(14)
    nums = [rng.randint(-1000, 1000) for _ in range(20_000)]
    t = time.perf_counter()
    subarray_sum(nums, 7)
    assert time.perf_counter() - t < 2.0


def test_random_against_brute_force():
    rng = random.Random(14)
    for _ in range(2000):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(1, 15))]
        k = rng.randint(-8, 8)
        assert subarray_sum(nums, k) == brute_force(nums, k), (nums, k)

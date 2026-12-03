import importlib.util
import pathlib
import random
import time
from collections import Counter

_spec = importlib.util.spec_from_file_location("day13", pathlib.Path(__file__).with_name("solution.py"))
sol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sol)
majority = sol.Solution().majorityElement


def brute_force(nums):
    value, freq = Counter(nums).most_common(1)[0]
    assert freq > len(nums) // 2
    return value


def test_leetcode_examples():
    assert majority([3, 2, 3]) == 3
    assert majority([2, 2, 1, 1, 1, 2, 2]) == 2


def test_single_vote():
    assert majority([7]) == 7


def test_majority_at_the_end():
    assert majority([1, 2, 3, 4, 5, 5, 5, 5, 5]) == 5


def test_negatives():
    assert majority([-1, -1, 2, -1]) == -1


def test_all_same():
    assert majority([4] * 10) == 4


def test_large_is_linear_time():
    nums = [9] * 50_001 + list(range(49_999))
    random.Random(13).shuffle(nums)
    t = time.perf_counter()
    assert majority(nums) == 9
    assert time.perf_counter() - t < 2.0


def test_random_against_counter():
    rng = random.Random(13)
    for _ in range(3000):
        n = rng.randint(1, 30)
        winner = rng.randint(-5, 5)
        k = n // 2 + 1 + rng.randint(0, n - n // 2 - 1)
        nums = [winner] * k + [rng.choice([v for v in range(-5, 6) if v != winner]) for _ in range(n - k)]
        rng.shuffle(nums)
        assert majority(nums) == brute_force(nums), nums

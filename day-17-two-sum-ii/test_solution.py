import importlib.util
import pathlib
import random
import time

_spec = importlib.util.spec_from_file_location("day17", pathlib.Path(__file__).with_name("solution.py"))
sol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sol)
two_sum = sol.Solution().twoSum


def brute_force(numbers, target):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return [i + 1, j + 1]
    return []


def test_leetcode_examples():
    assert two_sum([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum([2, 3, 4], 6) == [1, 3]
    assert two_sum([-1, 0], -1) == [1, 2]


def test_zomato_menu():
    menu = [80, 120, 150, 210, 250, 320, 450]
    assert two_sum(menu, 470) == [3, 6]
    assert two_sum(menu, 530) == [1, 7]


def test_duplicates_and_negatives():
    assert two_sum([0, 0, 3, 4], 0) == [1, 2]
    assert two_sum([-5, -3, -1, 2, 8], -8) == [1, 2]
    assert two_sum([1, 2, 2, 9], 4) == [2, 3]


def test_large_is_linear_time():
    n = 300_000
    numbers = list(range(n))
    t = time.perf_counter()
    assert two_sum(numbers, (n - 2) + (n - 1)) == [n - 1, n]
    assert time.perf_counter() - t < 2.0


def test_random_against_brute_force():
    rng = random.Random(17)
    for _ in range(3000):
        n = rng.randint(2, 12)
        numbers = sorted(rng.randint(-20, 20) for _ in range(n))
        i, j = sorted(rng.sample(range(n), 2))
        target = numbers[i] + numbers[j]
        # keep only inputs with exactly one answer, like LeetCode promises
        pairs = {(a, b) for a in range(n) for b in range(a + 1, n) if numbers[a] + numbers[b] == target}
        if len({(numbers[a], numbers[b]) for a, b in pairs}) != 1 or len(pairs) != 1:
            continue
        assert two_sum(numbers, target) == brute_force(numbers, target), (numbers, target)

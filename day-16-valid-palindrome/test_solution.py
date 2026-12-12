import importlib.util
import pathlib
import random
import time

_spec = importlib.util.spec_from_file_location("day16", pathlib.Path(__file__).with_name("solution.py"))
sol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sol)
is_pal = sol.Solution().isPalindrome


def brute_force(s):
    clean = [ch.lower() for ch in s if ch.isalnum()]
    return clean == clean[::-1]


def test_leetcode_examples():
    assert is_pal("A man, a plan, a canal: Panama") is True
    assert is_pal("race a car") is False
    assert is_pal(" ") is True


def test_desi_words():
    assert is_pal("MALAYALAM") is True
    assert is_pal("Nitin") is True
    assert is_pal("Naman!") is True


def test_digits_count():
    assert is_pal("0P") is False
    assert is_pal("12321") is True
    assert is_pal("1a2") is False


def test_only_punctuation():
    assert is_pal(".,!?") is True


def test_large_is_linear_time():
    half = "".join(random.Random(16).choice("abcXYZ019 ,.") for _ in range(200_000))
    s = half + half[::-1]
    t = time.perf_counter()
    assert is_pal(s) is True
    assert time.perf_counter() - t < 2.0


def test_random_against_brute_force():
    rng = random.Random(16)
    for _ in range(5000):
        s = "".join(rng.choice("aAbB1 ,.:") for _ in range(rng.randint(0, 12)))
        assert is_pal(s) == brute_force(s), s

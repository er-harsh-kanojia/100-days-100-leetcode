import copy
import importlib.util
import pathlib
import random

_spec = importlib.util.spec_from_file_location("day12", pathlib.Path(__file__).with_name("solution.py"))
sol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sol)
is_valid = sol.Solution().isValidSudoku

EXAMPLE_1 = [
    ["5", "3", ".", ".", "7", ".", ".", ".", "."],
    ["6", ".", ".", "1", "9", "5", ".", ".", "."],
    [".", "9", "8", ".", ".", ".", ".", "6", "."],
    ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
    ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
    ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
    [".", "6", ".", ".", ".", ".", "2", "8", "."],
    [".", ".", ".", "4", "1", "9", ".", ".", "5"],
    [".", ".", ".", ".", "8", ".", ".", "7", "9"],
]


def empty():
    return [["."] * 9 for _ in range(9)]


def brute_force(board):
    """Three separate passes: rows, then columns, then boxes."""
    def ok(cells):
        digits = [v for v in cells if v != "."]
        return len(digits) == len(set(digits))

    rows = all(ok(board[r]) for r in range(9))
    cols = all(ok([board[r][c] for r in range(9)]) for c in range(9))
    boxes = all(
        ok([board[br + i][bc + j] for i in range(3) for j in range(3)])
        for br in (0, 3, 6)
        for bc in (0, 3, 6)
    )
    return rows and cols and boxes


def test_leetcode_example_1():
    assert is_valid(EXAMPLE_1) is True


def test_leetcode_example_2_sharma_ji():
    board = copy.deepcopy(EXAMPLE_1)
    board[0][0] = "8"  # 8 is already at (2, 2) in the same box
    assert is_valid(board) is False


def test_empty_board_is_valid():
    assert is_valid(empty()) is True


def test_duplicate_in_row_only():
    board = empty()
    board[4][0] = board[4][8] = "7"
    assert is_valid(board) is False


def test_duplicate_in_column_only():
    board = empty()
    board[0][5] = board[8][5] = "3"
    assert is_valid(board) is False


def test_duplicate_in_box_only():
    board = empty()
    board[3][6] = board[5][8] = "9"  # both in box 5, different row and column
    assert is_valid(board) is False


def test_box_index_formula():
    # (4, 7) -> 1 * 3 + 2 = box 5
    assert (4 // 3) * 3 + 7 // 3 == 5


def test_random_against_three_passes():
    rng = random.Random(12)
    for _ in range(3000):
        board = empty()
        for _ in range(rng.randint(0, 30)):
            board[rng.randrange(9)][rng.randrange(9)] = str(rng.randint(1, 9))
        assert is_valid(board) == brute_force(board)

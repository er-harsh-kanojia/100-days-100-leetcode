# Day 15/100 — Sort Colors

**LeetCode #75** · Medium · Dutch National Flag (3 pointers)
Problem: https://leetcode.com/problems/sort-colors/

## Idea (Hinglish)
Bikhre hue rang, ek hi loop mein Tiranga 🇮🇳: `0` = saffron, `1` = white, `2` = green. Array ko **usi jagah** sort karna hai, `sort()` mana hai.

`[2, 0, 2, 1, 1, 0]` → `[0, 0, 1, 1, 2, 2]`

Pehla idea: gin lo (kitne 0, 1, 2) aur array dobara bhar do. Kaam karta hai, par **do pass** lagte hain.

Trick, **3 pointers**:
- `low`: agla saffron (0) yahan jaayega
- `high`: agla green (2) yahan jaayega
- `mid`: jo abhi check ho raha hai

| `nums[mid]` | kya karo |
|---|---|
| 0 (saffron) | `low` se swap, `low++`, `mid++` |
| 1 (white) | bas `mid++` |
| 2 (green) | `high` se swap, `high--`, **`mid` wahin** (high se aaya rang abhi check nahi hua) |

`mid > high` hote hi kaam khatam. Isko **Dutch National Flag algorithm** kehte hain.

## Complexity
- Time: **O(n)**, ek hi pass
- Space: **O(1)**

## Run the tests
```bash
python -m pytest day-15-sort-colors
```

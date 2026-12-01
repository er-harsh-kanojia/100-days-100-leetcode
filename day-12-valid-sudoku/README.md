# Day 12/100 — Valid Sudoku

**LeetCode #36** · Medium · HashSet
Problem: https://leetcode.com/problems/valid-sudoku/

## Idea (Hinglish)
Sharma ji roz subah chai ke saath newspaper ka Sudoku bharte hain aur bolte hain "ho gaya!" ☕ Humein check karna hai ki board **valid** hai ya nahi:
kisi bhi **row**, **column** ya **3×3 dabbe** mein koi number do baar nahi aana chahiye. Khaali cells (`.`) ko skip karo. (Solvable hai ya nahi, woh nahi poochha.)

Pehla idea: rows check karo, phir columns, phir dabbe. Board teen baar ghoomna padega.

Smart idea: **teen chowkidar** 🛡️, har ek ke paas ek register (HashSet).
1. 9 sets rows ke liye, 9 columns ke liye, 9 dabbon ke liye.
2. Har bhare hue cell pe teeno se poocho: yeh number pehle se hai?
   - Haan → `False`.
   - Nahi → teeno register mein likh do, aage badho.

Dabba number kaise nikaalein? Board ke 9 dabbe 0 se 8 tak, left se right:
- `row // 3` batata hai dabba upar (0), beech (1) ya neeche (2) wali line mein hai.
- `col // 3` batata hai left (0), beech (1) ya right (2).
- Har line mein 3 dabbe, toh **`box = (row // 3) * 3 + col // 3`**.

Example: row 4, column 7 → `4 // 3 = 1`, `7 // 3 = 2` → `1 * 3 + 2 = 5` → **dabba 5**.

## Complexity
- Time: **O(81)**, har cell ek baar (n×n board ke liye O(n²))
- Space: **O(81)**, 27 chhote sets

## Run the tests
```bash
python -m pytest day-12-valid-sudoku
```

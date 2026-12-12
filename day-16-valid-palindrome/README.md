# Day 16/100 — Valid Palindrome

**LeetCode #125** · Easy · Two Pointers
Problem: https://leetcode.com/problems/valid-palindrome/

## Idea (Hinglish)
Malayalam ko ulta padho, phir bhi Malayalam 🔁. Nitin ulta, phir bhi Nitin. Yeh hai **palindrome**.

LeetCode ka twist: **sirf letters aur numbers** ginne hain, aur **capital = small**.

- `"A man, a plan, a canal: Panama"` → **true**
- `"race a car"` → **false**

Simple tarika: faltu characters hatao, sab small karo, ulta karke compare karo. Kaam karta hai, par **nayi string = O(n) extra memory**.

Smart tarika, **two pointers**:
1. `l` left se, `r` right se.
2. Letter/number nahi hai? **Skip**.
3. Dono ko small karke compare: alag → **false**, same → dono andar.
4. Beech tak pahunch gaye → **true**.

## Complexity
- Time: **O(n)**
- Space: **O(1)**

## Run the tests
```bash
python -m pytest day-16-valid-palindrome
```

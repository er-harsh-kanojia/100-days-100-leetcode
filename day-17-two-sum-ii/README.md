# Day 17/100 · Two Sum II (Input Array Is Sorted)

**LeetCode #167** · Medium · Two Pointers
Problem: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

## Idea (Hinglish)
Zomato ka ₹470 gift card, aaj raat expire 🍛. Rule: **exactly 2 dishes**, ₹1 bhi waste nahi.
Menu pehle se **sorted** hai: `80, 120, 150, 210, 250, 320, 450`.

Simple tarika: har dish ko har dish ke saath jodo. **O(n²)**, 1000 dishes = ~5 lakh jodiyan.

Day 1 wala HashMap bhi chalega, par **O(n) extra memory**, aur yeh question bolta hai: **constant extra space**.

Smart tarika, **two pointers**:
1. `l` sabse sasti dish pe, `r` sabse mehengi pe.
2. Total **zyada** → `r` peeche. Total **kam** → `l` aage.
3. Barabar → answer `[l + 1, r + 1]` (positions 1 se shuru).

| L | R | total | action |
|---|---|---|---|
| 80 | 450 | 530 | zyada → R peeche |
| 80 | 320 | 400 | kam → L aage |
| 120 | 320 | 440 | kam → L aage |
| 150 | 320 | 470 | ✅ `[3, 6]` |

Yeh isliye chalta hai kyunki list sorted hai.

## Complexity
- Time: **O(n)**
- Space: **O(1)**

## Run the tests
```bash
python -m pytest day-17-two-sum-ii
```

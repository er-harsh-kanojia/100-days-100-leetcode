# Day 13/100 — Majority Element

**LeetCode #169** · Easy · Boyer-Moore Voting
Problem: https://leetcode.com/problems/majority-element/

## Idea (Hinglish)
Sharma ji ke ghar mein dinner ka election 🗳️: Biryani (`2`) ya Pizza (`1`)? Ek dish ko **aadhe se zyada** vote mile hain. Woh dish batao, aur **extra memory nahi** leni.

`[2, 2, 1, 1, 1, 2, 2]` → **2**

Pehle ideas:
- HashMap mein har vote gino → O(n) time, par **O(n) space**.
- Sort karke beech wala utha lo → **O(n log n)**.

Smart idea, **Boyer-Moore Voting**: sirf do cheezein yaad rakho, `candidate` aur `count`.
1. `count == 0` → yeh vote naya candidate.
2. Same vote → `count + 1`.
3. Alag vote → `count − 1`. Matlab ek Biryani wala aur ek Pizza wala, **jodi bana ke bahar**.

| vote | 2 | 2 | 1 | 1 | 1 | 2 | 2 |
|---|---|---|---|---|---|---|---|
| candidate | 2 | 2 | 2 | 2 | 1 | 1 | 2 |
| count | 1 | 2 | 1 | 0 | 1 | 0 | 1 |

Kyun kaam karta hai? Har jodi mein majority ka zyada se zyada ek vote jaata hai, aur saath mein doosre ka bhi ek. Majority ke paas aadhe se zyada vote hain, toh woh poora cancel ho hi nahi sakta. Last mein wahi bachta hai.

## Complexity
- Time: **O(n)**
- Space: **O(1)**

## Run the tests
```bash
python -m pytest day-13-majority-element
```

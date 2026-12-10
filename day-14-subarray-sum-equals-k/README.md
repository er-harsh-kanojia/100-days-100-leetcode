# Day 14/100 — Subarray Sum Equals K

**LeetCode #560** · Medium · Prefix Sum + HashMap
Problem: https://leetcode.com/problems/subarray-sum-equals-k/

## Idea (Hinglish)
Tumhari UPI history 📱: har din ka kharcha (sau rupaye mein), beech mein **cashback** (minus) bhi. Batao, kitne **lagataar dino** ke tukdon ka total exactly `K` hai?

`nums = [3, 4, 7, 2, -3, 1, 4, 2]`, `K = 7` → **4** tukde: `[3,4]`, `[7]`, `[7,2,-3,1]`, `[1,4,2]`

Pehle ideas:
- Har din se shuru karke aage jodo → do loop, **O(n²)**, bade input pe TLE.
- Sliding window → **fail**, kyunki cashback (negative) se total kabhi bhi ghat sakta hai.

Trick, **running total (prefix sum)**, jaise passbook:
- Aaj tak ka total `20` hai, aur pehle kisi din total `13` tha → beech ke dino ka kharcha `20 − 13 = 7`.
- Toh har din bas itna poocho: **`total − K` pehle kitni baar aaya?** Iske liye HashMap `{total: kitni baar}`, shuru mein `{0: 1}`.

| din | 3 | 4 | 7 | 2 | −3 | 1 | 4 | 2 |
|---|---|---|---|---|---|---|---|---|
| running total | 3 | 7 | 14 | 16 | 13 | 14 | 18 | 20 |
| total − 7 | −4 | **0** ✓ | **7** ✓ | 9 | 6 | **7** ✓ | 11 | **13** ✓ |
| count | 0 | 1 | 2 | 2 | 2 | 3 | 3 | 4 |

## Complexity
- Time: **O(n)**
- Space: **O(n)**

## Run the tests
```bash
python -m pytest day-14-subarray-sum-equals-k
```

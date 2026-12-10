class Solution:
    def subarraySum(self, nums, k):
        seen = {0: 1}  # shuru mein total 0, ek baar
        total = count = 0
        for x in nums:
            total += x  # passbook ka running total
            count += seen.get(total - k, 0)  # total - k pehle jitni baar aaya, utne tukde mile
            seen[total] = seen.get(total, 0) + 1  # yeh total bhi map mein daal do
        return count

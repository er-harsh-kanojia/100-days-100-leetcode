class Solution:
    def majorityElement(self, nums):
        cand, count = None, 0  # sirf do cheezein yaad rakho
        for x in nums:
            if count == 0:  # count zero: yeh vote naya candidate
                cand = x
            count += 1 if x == cand else -1  # same: +1, alag: jodi bahar
        return cand

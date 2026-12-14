class Solution:
    def twoSum(self, numbers, target):
        l, r = 0, len(numbers) - 1  # left sabse sasti dish pe, right sabse mehengi pe
        while l < r:
            s = numbers[l] + numbers[r]
            if s == target:  # bilkul barabar
                return [l + 1, r + 1]  # position 1 se shuru hoti hai
            if s < target:  # kam pad gaya: left aage (thodi mehengi dish)
                l += 1
            else:  # zyada ho gaya: right peeche (mehengi dish hatao)
                r -= 1
        return []  # LeetCode guarantee karta hai ki answer hamesha milega

class Solution:
    def sortColors(self, nums):
        # 0 = saffron, 1 = white, 2 = green: ek hi loop mein Tiranga
        low, mid, high = 0, 0, len(nums) - 1  # low: agla 0 yahan, high: agla 2 yahan, mid: abhi check
        while mid <= high:
            if nums[mid] == 0:  # saffron: low se swap, dono aage
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:  # white: bas mid aage
                mid += 1
            else:  # green: high se swap, high peeche, mid wahin (naya rang abhi check nahi hua)
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1

class Solution:
    def isPalindrome(self, s):
        l, r = 0, len(s) - 1  # ek left se, ek right se
        while l < r:
            if not s[l].isalnum():  # faltu character (space, comma...): skip
                l += 1
            elif not s[r].isalnum():
                r -= 1
            elif s[l].lower() != s[r].lower():  # capital small same, phir bhi alag? false
                return False
            else:  # same hai: dono andar
                l += 1
                r -= 1
        return True  # beech tak pahunch gaye

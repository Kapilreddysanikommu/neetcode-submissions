class Solution:
    def isPalindrome(self, s: str) -> bool:
        """p = "".join(c.lower() for c in s if c.isalnum())
        for i in range(len(p)//2):
            if p[i] != p[len(p) - 1 -i]:
                return False
        return True"""
        l = 0
        r = len(s) - 1
        while l < r:
            if not s[l].isalnum():
                l += 1
                continue
            if not s[r].isalnum():
                r -= 1
                continue
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True

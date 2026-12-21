class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Same Length
        if len(s) != len(t):
            return False

        x = {}
        y = {}
        for i in range(0,len(s)):
          x[s[i]] = 1 + x.get(s[i], 0)
          y[t[i]] = 1 + y.get(t[i], 0)
        
        return x == y
        
        
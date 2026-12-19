class Solution:
    def isDecomposable(self, s: str) -> bool:
        n = len(s)
        twos = 0
        l = 0
        while l < n:
            r = l
            while r < n and s[r] == s[l]:
                r += 1
            length = r - l
            if length % 3 == 1:
                return False
            if length % 3 == 2:
                twos += 1
            l = r
        return twos == 1
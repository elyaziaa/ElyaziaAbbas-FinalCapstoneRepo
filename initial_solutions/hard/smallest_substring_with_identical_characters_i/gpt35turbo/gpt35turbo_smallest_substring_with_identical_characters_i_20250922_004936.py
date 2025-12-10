class Solution:
    def minLength(self, s: str, numOps: int):
        n = len(s)
        res = 1
        for i in range(n):
            for j in range(i, n):
                if s[i] != s[j] and j - i <= numOps:
                    res = max(res, j - i + 1)
        return res
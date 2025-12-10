class Solution:
    def hasMatch(self, s: str, p: str):
        idx = p.index('*')
        return p[:idx] in s or p[idx+1:] in s
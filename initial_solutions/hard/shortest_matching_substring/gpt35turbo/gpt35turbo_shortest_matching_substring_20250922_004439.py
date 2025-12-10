class Solution:
    def shortestMatchingSubstring(self, s: str, p: str):
        if p[0] == '*' and p[-1] == '*':
            return 0
        if p[0] == '*':
            p = p[::-1]
            s = s[::-1]
        idx1 = p.index('*')
        idx2 = len(p) - p[::-1].index('*') - 1
        if p[:idx1] not in s or p[idx2+1:] not in s:
            return -1
        return len(s[s.index(p[:idx1]):s.rindex(p[idx2+1])+len(p[idx2+1])])
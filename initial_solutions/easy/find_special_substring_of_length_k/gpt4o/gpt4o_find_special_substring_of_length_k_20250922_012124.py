class Solution:
    def hasSpecialSubstring(self, s, k):
        n = len(s)
        for i in range(n - k + 1):
            if all(s[i] == s[j] for j in range(i, i + k)):
                if (i == 0 or s[i - 1] != s[i]) and (i + k == n or s[i + k] != s[i]):
                    return True
        return False
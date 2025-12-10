class Solution:
    def getEncryptedString(self, s, k):
        n = len(s)
        k = k % n
        return s[-k:] + s[:-k]
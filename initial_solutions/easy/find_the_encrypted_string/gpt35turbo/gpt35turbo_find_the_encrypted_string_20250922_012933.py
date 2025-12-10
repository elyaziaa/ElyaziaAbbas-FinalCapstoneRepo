class Solution:
    def getEncryptedString(self, s, k):
        encrypted = ""
        for i in range(len(s)):
            encrypted += s[(i + k) % len(s)]
        return encrypted
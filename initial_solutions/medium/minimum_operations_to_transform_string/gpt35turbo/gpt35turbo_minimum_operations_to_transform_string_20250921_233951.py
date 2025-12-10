class Solution:
    def minOperations(self, s: str):
        count = 0
        for char in s:
            count += min(ord(char) - ord('a'), ord('z') - ord(char) + 1)
        return count
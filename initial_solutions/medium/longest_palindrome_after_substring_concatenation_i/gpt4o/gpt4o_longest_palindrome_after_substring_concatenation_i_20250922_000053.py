class Solution:
    def longestPalindrome(self, s, t):
        def is_palindrome(x):
            return x == x[::-1]
        
        max_len = 0
        for i in range(len(s) + 1):
            for j in range(len(t) + 1):
                combined = s[:i] + t[:j]
                if is_palindrome(combined):
                    max_len = max(max_len, len(combined))
        return max_len
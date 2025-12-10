class Solution:
    def longestPalindrome(self, s: str, t: str):
        def is_palindrome(s):
            return s == s[::-1]
        
        max_len = 0
        for i in range(len(s)+1):
            for j in range(len(t)+1):
                new_str = s[:i] + t[:j]
                if is_palindrome(new_str):
                    max_len = max(max_len, len(new_str))
        
        return max_len
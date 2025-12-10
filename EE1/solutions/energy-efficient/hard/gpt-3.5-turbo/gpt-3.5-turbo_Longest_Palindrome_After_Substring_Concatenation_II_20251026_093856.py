class Solution:
    def longestPalindrome(self, s: str, t: str) -> int:
        def is_palindrome(s):
            return s == s[::-1]
        
        def longest_palindrome(s, t):
            res = 0
            for i in range(len(s)+1):
                for j in range(len(t)+1):
                    if is_palindrome(s[:i] + t[:j]):
                        res = max(res, i+j)
            return res
        
        return longest_palindrome(s, t)
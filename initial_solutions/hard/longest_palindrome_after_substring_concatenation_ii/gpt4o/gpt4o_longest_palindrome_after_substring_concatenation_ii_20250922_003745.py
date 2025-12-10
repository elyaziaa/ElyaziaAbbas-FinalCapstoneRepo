class Solution:
    def longestPalindrome(self, s, t):
        def is_palindrome(x):
            return x == x[::-1]
        
        max_len = 0
        for i in range(len(s) + 1):
            for j in range(i, len(s) + 1):
                for k in range(len(t) + 1):
                    for l in range(k, len(t) + 1):
                        combined = s[i:j] + t[k:l]
                        if is_palindrome(combined):
                            max_len = max(max_len, len(combined))
        return max_len
class Solution:
    def countBinaryPalindromes(self, n):
        def is_palindrome(s):
            return s == s[::-1]
        
        count = 0
        for k in range(n + 1):
            if is_palindrome(bin(k)[2:]):
                count += 1
        return count
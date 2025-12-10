class Solution:
    def smallestPalindrome(self, s, k):
        if k > 1:
            return ""
        
        return s[::-1]
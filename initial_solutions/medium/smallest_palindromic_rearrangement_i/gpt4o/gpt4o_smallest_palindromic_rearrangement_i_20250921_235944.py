class Solution:
    def smallestPalindrome(self, s):
        from collections import Counter
        
        count = Counter(s)
        half = []
        middle = ''
        
        for char in sorted(count):
            if count[char] % 2 == 1:
                middle = char
            half.append(char * (count[char] // 2))
        
        half_str = ''.join(half)
        return half_str + middle + half_str[::-1]
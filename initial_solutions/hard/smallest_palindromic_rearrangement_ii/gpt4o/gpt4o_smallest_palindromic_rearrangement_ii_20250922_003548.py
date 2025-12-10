class Solution:
    def smallestPalindrome(self, s, k):
        from collections import Counter
        from itertools import permutations
        
        def is_palindrome(s):
            return s == s[::-1]
        
        def generate_half_palindromes(s):
            count = Counter(s)
            half = []
            middle = []
            for char, freq in count.items():
                if freq % 2 != 0:
                    middle.append(char)
                half.extend([char] * (freq // 2))
            if len(middle) > 1:
                return []
            return half, middle
        
        half, middle = generate_half_palindromes(s)
        if not half and middle:
            return s if k == 1 else ""
        
        half_permutations = set(permutations(half))
        palindromes = []
        
        for half_perm in sorted(half_permutations):
            half_str = ''.join(half_perm)
            if middle:
                palindrome = half_str + middle[0] + half_str[::-1]
            else:
                palindrome = half_str + half_str[::-1]
            palindromes.append(palindrome)
        
        if k > len(palindromes):
            return ""
        
        return palindromes[k - 1]
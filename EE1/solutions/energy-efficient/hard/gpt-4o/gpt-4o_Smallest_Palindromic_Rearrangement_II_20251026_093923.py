from collections import Counter

class Solution:
    def solve(self, s, k):
        def generate_half_palindrome(half, k):
            if k == 0:
                return []
            result = []
            def backtrack(path, counter):
                if len(path) == len(half):
                    result.append(''.join(path))
                    return
                for char in sorted(counter):
                    if counter[char] > 0:
                        counter[char] -= 1
                        path.append(char)
                        backtrack(path, counter)
                        path.pop()
                        counter[char] += 1
                        if len(result) == k:
                            return
            backtrack([], Counter(half))
            return result
        
        n = len(s)
        counter = Counter(s)
        odd_count = sum(1 for count in counter.values() if count % 2 != 0)
        if odd_count > 1:
            return ""
        
        half = []
        middle = ''
        for char, count in counter.items():
            if count % 2 != 0:
                middle = char
            half.extend(char * (count // 2))
        
        half_palindromes = generate_half_palindrome(half, k)
        if len(half_palindromes) < k:
            return ""
        
        half_palindrome = half_palindromes[k - 1]
        return half_palindrome + middle + half_palindrome[::-1]

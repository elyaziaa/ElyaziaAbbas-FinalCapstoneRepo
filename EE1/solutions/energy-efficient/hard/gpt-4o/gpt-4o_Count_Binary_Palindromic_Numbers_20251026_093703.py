class Solution:
    def solve(self, n):
        def is_palindrome(s):
            return s == s[::-1]

        def count_binary_palindromes(limit):
            count = 0
            for i in range(limit + 1):
                if is_palindrome(bin(i)[2:]):
                    count += 1
            return count

        return count_binary_palindromes(n)

class Solution:
    def solve(self, s, t):
        def longest_palindrome_substring(s):
            n = len(s)
            if n == 0:
                return 0
            dp = [[False] * n for _ in range(n)]
            max_len = 1
            for i in range(n):
                dp[i][i] = True
            for start in range(n - 1, -1, -1):
                for end in range(start + 1, n):
                    if s[start] == s[end]:
                        if end - start == 1 or dp[start + 1][end - 1]:
                            dp[start][end] = True
                            max_len = max(max_len, end - start + 1)
            return max_len

        def longest_palindrome_by_concatenation(s, t):
            max_len = 0
            for i in range(len(s) + 1):
                for j in range(len(t) + 1):
                    combined = s[:i] + t[j:]
                    max_len = max(max_len, longest_palindrome_substring(combined))
            return max_len

        return longest_palindrome_by_concatenation(s, t)

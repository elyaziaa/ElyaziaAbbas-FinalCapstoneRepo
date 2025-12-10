class Solution:
    def solve(self, words):
        def longest_common_prefix(s1, s2):
            min_len = min(len(s1), len(s2))
            for i in range(min_len):
                if s1[i] != s2[i]:
                    return i
            return min_len

        n = len(words)
        if n == 1:
            return [0]

        # Precompute the longest common prefix between adjacent pairs
        lcp = [0] * (n - 1)
        for i in range(n - 1):
            lcp[i] = longest_common_prefix(words[i], words[i + 1])

        result = [0] * n
        for i in range(n):
            if i == 0:
                result[i] = lcp[1] if n > 2 else 0
            elif i == n - 1:
                result[i] = lcp[n - 3] if n > 2 else 0
            else:
                result[i] = max(lcp[i - 1], lcp[i])

        return result

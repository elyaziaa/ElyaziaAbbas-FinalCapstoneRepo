class Solution:
    def minLength(self, s, numOps):
        def max_identical_length(s, numOps, target):
            left = 0
            max_len = 0
            flips = 0
            for right in range(len(s)):
                if s[right] != target:
                    flips += 1
                while flips > numOps:
                    if s[left] != target:
                        flips -= 1
                    left += 1
                max_len = max(max_len, right - left + 1)
            return max_len

        max_0s = max_identical_length(s, numOps, '0')
        max_1s = max_identical_length(s, numOps, '1')
        return min(max_0s, max_1s)
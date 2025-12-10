class Solution:
    def solve(self, words, k):
        def longest_common_prefix_length(a, b):
            min_len = min(len(a), len(b))
            for i in range(min_len):
                if a[i] != b[i]:
                    return i
            return min_len

        n = len(words)
        if k > n - 1:
            return [0] * n

        sorted_words = sorted(words)
        prefix_lengths = [0] * (n - 1)

        for i in range(n - 1):
            prefix_lengths[i] = longest_common_prefix_length(sorted_words[i], sorted_words[i + 1])

        answer = [0] * n

        for i in range(n):
            left = 0
            right = 0
            max_prefix = 0

            while right < n - 1:
                if right == i:
                    right += 1
                    continue
                if left == i:
                    left += 1
                    continue

                if right - left + 1 < k:
                    right += 1
                else:
                    max_prefix = max(max_prefix, prefix_lengths[right - 1])
                    left += 1

            answer[i] = max_prefix

        return answer

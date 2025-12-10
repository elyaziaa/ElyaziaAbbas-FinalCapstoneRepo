class Solution:
    def maxDifference(self, s: str, k: int):
        max_diff = -1
        for i in range(len(s) - k + 1):
            freq = {}
            for j in range(i, i + k):
                if s[j] in freq:
                    freq[s[j]] += 1
                else:
                    freq[s[j]] = 1
            odd_freq = [freq[char] for char in freq if freq[char] % 2 != 0]
            even_freq = [freq[char] for char in freq if freq[char] % 2 == 0 and freq[char] != 0]
            if odd_freq and even_freq:
                max_diff = max(max_diff, max(odd_freq) - max(even_freq))
        return max_diff
class Solution:
    def maxDifference(self, s, k):
        def is_valid(freq):
            odd_char = even_char = None
            for char, count in freq.items():
                if count % 2 == 1:
                    if odd_char is None or count > freq[odd_char]:
                        odd_char = char
                elif count > 0:
                    if even_char is None or count > freq[even_char]:
                        even_char = char
            if odd_char is not None and even_char is not None:
                return freq[odd_char] - freq[even_char]
            return None

        max_diff = float('-inf')
        n = len(s)
        for start in range(n):
            freq = {}
            for end in range(start, n):
                char = s[end]
                if char in freq:
                    freq[char] += 1
                else:
                    freq[char] = 1
                if end - start + 1 >= k:
                    diff = is_valid(freq)
                    if diff is not None:
                        max_diff = max(max_diff, diff)
        return max_diff if max_diff != float('-inf') else -1
class Solution:
    def max_diff(self, s, k):
        def count_odd_even_freq(subs):
            freq = {}
            for char in subs:
                freq[char] = freq.get(char, 0) + 1
            odd_freq = [v for v in freq.values() if v % 2 != 0]
            even_freq = [v for v in freq.values() if v % 2 == 0]
            return sum(odd_freq) - max(even_freq) if even_freq else -1

        max_diff = -1
        for i in range(len(s) - k + 1):
            max_diff = max(max_diff, count_odd_even_freq(s[i:i+k]))
        
        return max_diff
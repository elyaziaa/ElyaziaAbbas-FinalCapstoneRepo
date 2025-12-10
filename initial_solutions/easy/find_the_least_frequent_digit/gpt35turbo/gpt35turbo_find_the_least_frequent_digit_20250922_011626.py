class Solution:
    def getLeastFrequentDigit(self, n: int):
        freq = [0] * 10
        for digit in str(n):
            freq[int(digit)] += 1
        min_freq = min(freq[1:])
        for i in range(1, 10):
            if freq[i] == min_freq:
                return i
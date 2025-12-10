class Solution:
    def getLeastFrequentDigit(self, n):
        digit_count = [0] * 10
        while n > 0:
            digit = n % 10
            digit_count[digit] += 1
            n //= 10
        min_frequency = float('inf')
        result_digit = 0
        for i in range(10):
            if 0 < digit_count[i] < min_frequency:
                min_frequency = digit_count[i]
                result_digit = i
        return result_digit
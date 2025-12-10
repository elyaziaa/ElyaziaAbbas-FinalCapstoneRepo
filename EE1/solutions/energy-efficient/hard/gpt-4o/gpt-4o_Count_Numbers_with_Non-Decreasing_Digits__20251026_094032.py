class Solution:
    def solve(self, nums):
        MOD = 10**9 + 7

        def is_non_decreasing(num_str, base):
            prev_digit = -1
            for char in num_str:
                digit = int(char, base)
                if digit < prev_digit:
                    return False
                prev_digit = digit
            return True

        def count_non_decreasing_up_to(n, base):
            if n == 0:
                return 1
            digits = []
            while n > 0:
                digits.append(n % base)
                n //= base
            digits.reverse()
            length = len(digits)
            dp = [[0] * base for _ in range(length + 1)]
            dp[0][0] = 1

            for i in range(1, length + 1):
                for j in range(base):
                    dp[i][j] = dp[i - 1][j]
                    if j > 0:
                        dp[i][j] += dp[i][j - 1]
                    dp[i][j] %= MOD

            result = 0
            prev_digit = 0
            for i in range(length):
                current_digit = digits[i]
                if current_digit > 0:
                    result += dp[length - i - 1][current_digit - 1]
                    result %= MOD
                if current_digit < prev_digit:
                    break
                prev_digit = current_digit
            else:
                result += 1
                result %= MOD

            return result

        l, r, b = nums
        l = int(l)
        r = int(r)
        b = int(b)

        count_r = count_non_decreasing_up_to(r, b)
        count_l_minus_1 = count_non_decreasing_up_to(l - 1, b)

        return (count_r - count_l_minus_1 + MOD) % MOD

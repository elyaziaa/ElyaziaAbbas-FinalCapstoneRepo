class Solution:
    def countNumbers(self, l, r, b):
        MOD = 10**9 + 7

        def to_base(n, base):
            if n == 0:
                return [0]
            digits = []
            while n:
                digits.append(n % base)
                n //= base
            return digits[::-1]

        def is_non_decreasing(digits):
            return all(digits[i] <= digits[i + 1] for i in range(len(digits) - 1))

        def count_up_to(n, base):
            digits = to_base(n, base)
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
                for j in range(prev_digit, current_digit):
                    result += dp[length - i - 1][j]
                    result %= MOD
                if i > 0 and digits[i] < digits[i - 1]:
                    break
                prev_digit = current_digit

            if is_non_decreasing(digits):
                result += 1
                result %= MOD

            return result

        l_int = int(l)
        r_int = int(r)
        count_r = count_up_to(r_int, b)
        count_l = count_up_to(l_int - 1, b)
        return (count_r - count_l + MOD) % MOD
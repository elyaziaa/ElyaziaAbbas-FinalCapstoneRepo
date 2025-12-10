class Solution:
    def distanceSum(self, m, n, k):
        MOD = 10**9 + 7

        def comb(n, r):
            if r > n:
                return 0
            if r == 0 or r == n:
                return 1
            num = 1
            den = 1
            for i in range(r):
                num = num * (n - i) % MOD
                den = den * (i + 1) % MOD
            return num * pow(den, MOD - 2, MOD) % MOD

        def sum_of_distances(size):
            total = 0
            for i in range(size):
                total += i * (size - i - 1)
            return total

        total_cells = m * n
        total_distance = 0

        for x1 in range(m):
            for x2 in range(m):
                if x1 != x2:
                    total_distance += abs(x1 - x2) * n * n * comb(total_cells - 2, k - 2)
                    total_distance %= MOD

        for y1 in range(n):
            for y2 in range(n):
                if y1 != y2:
                    total_distance += abs(y1 - y2) * m * m * comb(total_cells - 2, k - 2)
                    total_distance %= MOD

        return total_distance
class Solution:
    def solve(self, nums):
        n, k = nums
        factors = []
        def factorize(x):
            for i in range(1, int(x**0.5) + 1):
                if x % i == 0:
                    factors.append(i)
                    if i != x // i:
                        factors.append(x // i)
            factors.sort()

        factorize(n)
        if len(factors) < k:
            return []

        def backtrack(start, k, product, path):
            if k == 0:
                if product == n:
                    return path
                return None
            for i in range(start, len(factors)):
                if product * factors[i] > n:
                    break
                result = backtrack(i, k - 1, product * factors[i], path + [factors[i]])
                if result:
                    return result
            return None

        return backtrack(0, k, 1, [])

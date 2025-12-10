class Solution:
    def solve(self, nums, k, queries):
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        def x_value(nums, k, x):
            n = len(nums)
            prefix_prod = [1] * (n + 1)
            suffix_prod = [1] * (n + 1)
            for i in range(n):
                prefix_prod[i + 1] = (prefix_prod[i] * nums[i]) % k
            for i in range(n - 1, -1, -1):
                suffix_prod[i] = (suffix_prod[i + 1] * nums[i]) % k

            count = 0
            for i in range(n):
                if (prefix_prod[i] * suffix_prod[i + 1]) % k == x:
                    count += 1
            return count

        result = []
        for query in queries:
            index, value, start, x = query
            nums[index] = value
            result.append(x_value(nums[start:], k, x))
        
        return result
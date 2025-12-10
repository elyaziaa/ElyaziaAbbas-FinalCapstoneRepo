class Solution:
    def resultArray(self, nums, k):
        n = len(nums)
        prefix_mod = [0] * (n + 1)
        suffix_mod = [0] * (n + 1)
        result = [0] * k

        # Calculate prefix products modulo k
        prefix_product = 1
        for i in range(n):
            prefix_product = (prefix_product * nums[i]) % k
            prefix_mod[i + 1] = prefix_product

        # Calculate suffix products modulo k
        suffix_product = 1
        for i in range(n - 1, -1, -1):
            suffix_product = (suffix_product * nums[i]) % k
            suffix_mod[i] = suffix_product

        # Count the number of ways to achieve each remainder x
        for i in range(n):
            for j in range(i, n):
                if i == 0:
                    prefix = 1
                else:
                    prefix = prefix_mod[i]
                if j == n - 1:
                    suffix = 1
                else:
                    suffix = suffix_mod[j + 1]
                remaining_product = (prefix * suffix) % k
                result[remaining_product] += 1

        return result
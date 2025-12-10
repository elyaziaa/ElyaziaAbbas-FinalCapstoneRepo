class Solution:
    def magicalSum(self, m, k, nums):
        from itertools import permutations
        MOD = 10**9 + 7
        n = len(nums)
        result = 0
        
        def count_set_bits(x):
            return bin(x).count('1')
        
        for perm in permutations(range(n), m):
            bit_sum = sum(2**i for i in perm)
            if count_set_bits(bit_sum) == k:
                product = 1
                for index in perm:
                    product = (product * nums[index]) % MOD
                result = (result + product) % MOD
        
        return result
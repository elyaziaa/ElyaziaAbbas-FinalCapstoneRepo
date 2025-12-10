class Solution:
    def magicalSum(self, m, k, nums):
        MOD = 10**9 + 7
        
        def count_set_bits(num):
            count = 0
            while num:
                count += num & 1
                num >>= 1
            return count
        
        def array_product(seq):
            product = 1
            for idx in seq:
                product = (product * nums[idx]) % MOD
            return product
        
        def backtrack(seq, start, remaining_bits):
            if len(seq) == m:
                if remaining_bits == 0:
                    return array_product(seq)
                return 0
            
            total = 0
            for i in range(start, len(nums)):
                total = (total + backtrack(seq + [i], i + 1, remaining_bits - count_set_bits(2**i))) % MOD
            
            return total
        
        return backtrack([], 0, k)
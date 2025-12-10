class Solution:
    def solve(self, nums, k, limit):
        from itertools import combinations
        max_product = -1
        n = len(nums)
        
        for r in range(1, n + 1):
            for comb in combinations(range(n), r):
                alternating_sum = sum(nums[i] if i % 2 == 0 else -nums[i] for i in comb)
                if alternating_sum == k:
                    product = 1
                    for i in comb:
                        product *= nums[i]
                        if product > limit:
                            break
                    else:
                        max_product = max(max_product, product)
        
        return max_product

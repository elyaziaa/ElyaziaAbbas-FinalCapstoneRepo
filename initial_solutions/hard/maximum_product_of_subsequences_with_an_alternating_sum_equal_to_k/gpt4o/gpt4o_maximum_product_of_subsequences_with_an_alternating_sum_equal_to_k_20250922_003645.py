class Solution:
    def maxProduct(self, nums, k, limit):
        from itertools import combinations
        max_product = -1
        n = len(nums)
        
        for r in range(1, n + 1):
            for subseq in combinations(nums, r):
                alternating_sum = sum(subseq[i] if i % 2 == 0 else -subseq[i] for i in range(len(subseq)))
                if alternating_sum == k:
                    product = 1
                    for num in subseq:
                        product *= num
                        if product > limit:
                            break
                    else:
                        max_product = max(max_product, product)
        
        return max_product
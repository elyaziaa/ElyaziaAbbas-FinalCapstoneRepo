class Solution:
    def maxProduct(self, nums, k, limit):
        n = len(nums)
        res = -1
        
        for i in range(1 << n):
            subseq = []
            for j in range(n):
                if (i >> j) & 1:
                    subseq.append(nums[j])
            
            if not subseq:
                continue
            
            alt_sum = 0
            product = 1
            for idx, num in enumerate(subseq):
                if idx % 2 == 0:
                    alt_sum += num
                else:
                    alt_sum -= num
                product *= num
                
            if alt_sum == k and product <= limit:
                res = max(res, product)
        
        return res
class Solution:
    def resultArray(self, nums, k: int):
        n = len(nums)
        result = [0] * k
        
        for x in range(k):
            count = 0
            for i in range(n):
                if (nums[i] % k) == x:
                    count += 1
            result[x] = count * count
        
        return result
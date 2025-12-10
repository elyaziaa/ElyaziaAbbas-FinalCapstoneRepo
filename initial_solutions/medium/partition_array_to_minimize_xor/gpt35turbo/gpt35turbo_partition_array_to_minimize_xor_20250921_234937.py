class Solution:
    def minXor(self, nums, k):
        def check(mid):
            count = 1
            curr_xor = 0
            for num in nums:
                if curr_xor ^ num > mid:
                    count += 1
                    curr_xor = 0
                curr_xor ^= num
            return count <= k
        
        left, right = 0, 1 << 30
        while left < right:
            mid = (left + right) // 2
            if check(mid):
                right = mid
            else:
                left = mid + 1
        return left
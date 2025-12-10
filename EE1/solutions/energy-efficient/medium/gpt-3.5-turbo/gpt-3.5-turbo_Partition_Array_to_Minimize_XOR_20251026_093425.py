class Solution:
    def solve(self, nums, k):
        def check(mid):
            count = 1
            curr_xor = 0
            for num in nums:
                curr_xor ^= num
                if curr_xor > mid:
                    count += 1
                    curr_xor = num
            return count <= k
        
        left, right = 0, 2**31 - 1
        while left < right:
            mid = (left + right) // 2
            if check(mid):
                right = mid
            else:
                left = mid + 1
        return left
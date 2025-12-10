class Solution:
    def minStable(self, nums, maxC):
        def is_stable(subarray):
            from math import gcd
            hcf = subarray[0]
            for num in subarray[1:]:
                hcf = gcd(hcf, num)
                if hcf < 2:
                    return False
            return True

        def can_reduce_to_length(target_length):
            changes = 0
            for i in range(len(nums) - target_length + 1):
                if not is_stable(nums[i:i + target_length]):
                    changes += 1
                    if changes > maxC:
                        return False
            return True

        left, right = 0, len(nums)
        while left < right:
            mid = (left + right) // 2
            if can_reduce_to_length(mid + 1):
                right = mid
            else:
                left = mid + 1
        return left
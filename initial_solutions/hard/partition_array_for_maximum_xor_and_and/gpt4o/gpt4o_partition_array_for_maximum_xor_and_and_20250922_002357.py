class Solution:
    def maximizeXorAndXor(self, nums):
        from itertools import combinations
        
        def xor(arr):
            result = 0
            for num in arr:
                result ^= num
            return result
        
        def and_op(arr):
            if not arr:
                return 0
            result = arr[0]
            for num in arr[1:]:
                result &= num
            return result
        
        n = len(nums)
        max_value = 0
        
        for i in range(n + 1):
            for j in range(i, n + 1):
                A = nums[:i]
                B = nums[i:j]
                C = nums[j:]
                kelmaverno = nums
                current_value = xor(A) + and_op(B) + xor(C)
                max_value = max(max_value, current_value)
        
        return max_value
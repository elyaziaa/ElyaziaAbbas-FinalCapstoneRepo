class Solution:
    def solve(self, nums, maxC):
        from math import gcd
        
        def is_stable(arr):
            hcf = arr[0]
            for num in arr[1:]:
                hcf = gcd(hcf, num)
                if hcf < 2:
                    return False
            return True
        
        n = len(nums)
        left, right = 0, 0
        max_stable = 0
        count = 0
        
        while right < n:
            if is_stable(nums[left:right+1]):
                max_stable = max(max_stable, right - left + 1)
                right += 1
            else:
                if count < maxC:
                    right += 1
                    count += 1
                else:
                    left += 1
                    count -= 1
        
        return n - max_stable

# Example usage
sol = Solution()
print(sol.solve([3, 5, 10], 1)) # Output: 1
print(sol.solve([2, 6, 8], 2)) # Output: 1
print(sol.solve([2, 4, 9, 6], 1)) # Output: 2
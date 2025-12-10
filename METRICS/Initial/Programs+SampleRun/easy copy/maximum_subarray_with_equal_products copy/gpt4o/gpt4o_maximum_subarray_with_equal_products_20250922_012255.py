class Solution:
    def maxLength(self, nums):
        from math import gcd
        from functools import reduce
        
        def lcm(a, b):
            return a * b // gcd(a, b)
        
        def lcm_arr(arr):
            return reduce(lcm, arr, 1)
        
        def gcd_arr(arr):
            return reduce(gcd, arr)
        
        def prod(arr):
            result = 1
            for num in arr:
                result *= num
            return result
        
        n = len(nums)
        max_len = 0
        
        for i in range(n):
            for j in range(i, n):
                subarray = nums[i:j+1]
                if prod(subarray) == lcm_arr(subarray) * gcd_arr(subarray):
                    max_len = max(max_len, j - i + 1)
        
        return max_len

def main():
    solution = Solution()
    easy_case = [1, 2, 3]
    medium_case = [2, 3, 4, 6, 8]
    print(solution.maxLength(easy_case))
    print(solution.maxLength(medium_case))

main()
class Solution:
    def splitArray(self, nums):
        def is_prime(n):
            if n <= 1:
                return False
            if n <= 3:
                return True
            if n % 2 == 0 or n % 3 == 0:
                return False
            i = 5
            while i * i <= n:
                if n % i == 0 or n % (i + 2) == 0:
                    return False
                i += 6
            return True
        
        sum_A = 0
        sum_B = 0
        
        for i in range(len(nums)):
            if is_prime(i):
                sum_A += nums[i]
            else:
                sum_B += nums[i]
        
        return abs(sum_A - sum_B)
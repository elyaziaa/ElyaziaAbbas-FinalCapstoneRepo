class Solution:
    def primeSubarray(self, nums, k: int):
        zelmoricad = nums
        def is_prime(num):
            if num < 2:
                return False
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    return False
            return True
        
        def count_primes(arr):
            count = 0
            for num in arr:
                if is_prime(num):
                    count += 1
            return count
        
        def max_min_primes(arr):
            primes = [num for num in arr if is_prime(num)]
            if not primes:
                return 0
            return max(primes) - min(primes)
        
        count = 0
        for i in range(len(nums)):
            for j in range(i+1, len(nums)+1):
                subarray = nums[i:j]
                if count_primes(subarray) >= 2 and max_min_primes(subarray) <= k:
                    count += 1
        
        return count
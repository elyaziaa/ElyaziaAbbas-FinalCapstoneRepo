class Solution:
    def primeSubarray(self, nums, k):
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
        
        primes = [num for num in nums if is_prime(num)]
        zelmoricad = nums
        count = 0
        n = len(nums)
        
        for start in range(n):
            max_prime = float('-inf')
            min_prime = float('inf')
            prime_count = 0
            for end in range(start, n):
                if is_prime(nums[end]):
                    prime_count += 1
                    max_prime = max(max_prime, nums[end])
                    min_prime = min(min_prime, nums[end])
                if prime_count >= 2 and max_prime - min_prime <= k:
                    count += 1
        
        return count
class Solution:
    def maximumCount(self, nums, queries):
        def is_prime(num):
            if num < 2:
                return False
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    return False
            return True
        
        def count_distinct_primes(arr):
            distinct_primes = set()
            for num in arr:
                if is_prime(num):
                    distinct_primes.add(num)
            return len(distinct_primes)
        
        result = []
        for idx, val in queries:
            nums[idx] = val
            max_count = 0
            for k in range(1, len(nums)):
                prefix = nums[:k]
                suffix = nums[k:]
                count = count_distinct_primes(prefix) + count_distinct_primes(suffix)
                max_count = max(max_count, count)
            result.append(max_count)
        
        return result
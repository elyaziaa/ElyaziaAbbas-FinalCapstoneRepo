class Solution:
    def maximumCount(self, nums, queries):
        def is_prime(x):
            if x < 2:
                return False
            for i in range(2, int(x**0.5) + 1):
                if x % i == 0:
                    return False
            return True

        def distinct_primes_count(arr):
            return len(set(x for x in arr if is_prime(x)))

        results = []
        for idx, val in queries:
            nums[idx] = val
            max_distinct_primes = 0
            for k in range(1, len(nums)):
                prefix = nums[:k]
                suffix = nums[k:]
                distinct_primes = distinct_primes_count(prefix) + distinct_primes_count(suffix)
                max_distinct_primes = max(max_distinct_primes, distinct_primes)
            results.append(max_distinct_primes)
        return results

class Solution:
    def solve(self, nums, queries):
        def sieve_of_eratosthenes(max_num):
            is_prime = [True] * (max_num + 1)
            p = 2
            while (p * p <= max_num):
                if (is_prime[p] == True):
                    for i in range(p * p, max_num + 1, p):
                        is_prime[i] = False
                p += 1
            is_prime[0], is_prime[1] = False, False
            return is_prime

        def distinct_prime_count(arr):
            prime_set = set()
            for num in arr:
                if is_prime[num]:
                    prime_set.add(num)
            return len(prime_set)

        max_num = 10**5
        is_prime = sieve_of_eratosthenes(max_num)

        results = []
        n = len(nums)

        for idx, val in queries:
            nums[idx] = val
            max_distinct_primes = 0

            prefix_primes = set()
            suffix_primes = set()

            for k in range(1, n):
                if is_prime[nums[k - 1]]:
                    prefix_primes.add(nums[k - 1])
                suffix_primes = set()
                for j in range(k, n):
                    if is_prime[nums[j]]:
                        suffix_primes.add(nums[j])
                max_distinct_primes = max(max_distinct_primes, len(prefix_primes) + len(suffix_primes))

            results.append(max_distinct_primes)

        return results

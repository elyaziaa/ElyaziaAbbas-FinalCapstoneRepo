class Solution:
    def is_prime(self, num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    def get_primes(self, s):
        primes = set()
        for i in range(len(s)):
            for j in range(i+1, len(s)+1):
                num = int(s[i:j])
                if self.is_prime(num):
                    primes.add(num)
        return sorted(primes, reverse=True)

    def solve(self, s):
        primes = self.get_primes(s)
        if len(primes) == 0:
            return 0
        elif len(primes) == 1:
            return primes[0]
        else:
            return sum(primes[:3])
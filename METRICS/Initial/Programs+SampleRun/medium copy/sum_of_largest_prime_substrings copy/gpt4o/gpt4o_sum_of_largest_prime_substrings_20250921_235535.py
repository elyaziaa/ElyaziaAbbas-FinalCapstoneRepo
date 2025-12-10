class Solution:
    def sumOfLargestPrimes(self, s: str):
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
        
        primes = set()
        n = len(s)
        
        for i in range(n):
            for j in range(i + 1, n + 1):
                num = int(s[i:j])
                if is_prime(num):
                    primes.add(num)
        
        largest_primes = sorted(primes, reverse=True)[:3]
        return sum(largest_primes)

def main():
    solution = Solution()
    easy_case = "23"
    medium_case = "123456789"
    print(solution.sumOfLargestPrimes(easy_case))  # Expected output: 23
    print(solution.sumOfLargestPrimes(medium_case))  # Expected output: 17

main()
class Solution:
    def sumOfLargestPrimes(self, s):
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
            num = 0
            for j in range(i, n):
                num = num * 10 + int(s[j])
                if is_prime(num):
                    primes.add(num)
        
        largest_primes = sorted(primes, reverse=True)[:3]
        return sum(largest_primes)

def main():
    solution = Solution()
    easy_case = "233"
    medium_case = "123456789"
    print(solution.sumOfLargestPrimes(easy_case))
    print(solution.sumOfLargestPrimes(medium_case))

main()
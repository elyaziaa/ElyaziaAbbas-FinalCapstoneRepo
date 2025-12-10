class Solution:
    def sumOfLargestPrimes(self, s: str):
        def is_prime(num):
            if num < 2:
                return False
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    return False
            return True
        
        def get_substrings(s):
            substrings = set()
            for i in range(len(s)):
                for j in range(i+1, len(s)+1):
                    substrings.add(int(s[i:j]))
            return substrings
        
        def get_primes(substrings):
            primes = set()
            for num in substrings:
                if is_prime(num):
                    primes.add(num)
            return primes
        
        s_substrings = get_substrings(s)
        s_primes = get_primes(s_substrings)
        
        sorted_primes = sorted(s_primes, reverse=True)
        
        if len(sorted_primes) >= 3:
            return sum(sorted_primes[:3])
        else:
            return sum(sorted_primes)

def main():
    solution = Solution()
    easy_case = "23"
    medium_case = "123456"
    
    easy_result = solution.sumOfLargestPrimes(easy_case)
    medium_result = solution.sumOfLargestPrimes(medium_case)
    
    print(f"Easy case result: {easy_result}")
    print(f"Medium case result: {medium_result}")

main()
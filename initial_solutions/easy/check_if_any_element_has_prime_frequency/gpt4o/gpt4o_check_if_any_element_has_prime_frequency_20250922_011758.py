class Solution:
    def checkPrimeFrequency(self, nums):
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
        
        from collections import Counter
        freq = Counter(nums)
        
        for count in freq.values():
            if is_prime(count):
                return True
        return False
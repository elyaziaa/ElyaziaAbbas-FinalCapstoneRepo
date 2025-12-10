class Solution:
    def checkPrimeFrequency(self, nums):
        def is_prime(n):
            if n <= 1:
                return False
            for i in range(2, int(n ** 0.5) + 1):
                if n % i == 0:
                    return False
            return True
        
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        for key in freq:
            if is_prime(freq[key]):
                return True
        
        return False
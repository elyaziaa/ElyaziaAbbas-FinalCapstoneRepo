class Solution:
    def solve(self, nums):
        MOD = 10**9 + 7
        
        even_count = 0
        odd_count = 0
        
        for num in nums:
            if num % 2 == 0:
                even_count += 1
            else:
                odd_count += 1
        
        total = (2**even_count - 1) % MOD  # Subtract 1 to exclude empty subsequence
        total = (total * (2**odd_count - 1)) % MOD  # Subtract 1 to exclude empty subsequence
        
        return total
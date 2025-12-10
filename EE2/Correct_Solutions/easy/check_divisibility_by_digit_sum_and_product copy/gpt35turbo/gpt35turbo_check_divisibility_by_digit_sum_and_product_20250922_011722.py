class Solution:
    def checkDivisibility(self, n: int):
        digit_sum = sum(int(d) for d in str(n))
        digit_product = 1
        for d in str(n):
            digit_product *= int(d)
        
        total = digit_sum + digit_product
        
        return n % total == 0
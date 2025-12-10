class Solution:
    def smallestNumber(self, n, t):
        def digit_product(x):
            product = 1
            for digit in str(x):
                product *= int(digit)
            return product
        
        while True:
            if digit_product(n) % t == 0:
                return n
            n += 1
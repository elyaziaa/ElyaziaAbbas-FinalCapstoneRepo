class Solution:
    def smallestNumber(self, n, t):
        def digit_product(num):
            product = 1
            while num > 0:
                product *= num % 10
                num //= 10
            return product
        
        num = n
        while True:
            if digit_product(num) % t == 0:
                return num
            num += 1
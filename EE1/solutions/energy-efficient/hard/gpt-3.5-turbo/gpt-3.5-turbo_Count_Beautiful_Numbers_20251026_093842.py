class Solution:
    def solve(self, l, r):
        def is_beautiful(num):
            digits = [int(d) for d in str(num)]
            product = 1
            total = 0
            for digit in digits:
                product *= digit
                total += digit
            return product % total == 0
        
        count = 0
        for num in range(l, r+1):
            if is_beautiful(num):
                count += 1
        
        return count
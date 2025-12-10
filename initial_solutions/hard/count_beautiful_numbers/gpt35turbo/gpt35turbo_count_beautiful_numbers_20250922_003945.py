class Solution:
    def beautifulNumbers(self, l, r):
        def is_beautiful(num):
            digits = [int(d) for d in str(num)]
            product = 1
            total = sum(digits)
            for digit in digits:
                product *= digit
            return product % total == 0
        
        count = 0
        for i in range(l, r+1):
            if is_beautiful(i):
                count += 1
        
        return count
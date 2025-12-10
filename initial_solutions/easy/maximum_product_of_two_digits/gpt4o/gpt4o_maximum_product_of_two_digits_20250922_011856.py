class Solution:
    def maxProduct(self, n):
        digits = [int(d) for d in str(n)]
        max_product = 0
        for i in range(len(digits)):
            for j in range(i, len(digits)):
                product = digits[i] * digits[j]
                if product > max_product:
                    max_product = product
        return max_product
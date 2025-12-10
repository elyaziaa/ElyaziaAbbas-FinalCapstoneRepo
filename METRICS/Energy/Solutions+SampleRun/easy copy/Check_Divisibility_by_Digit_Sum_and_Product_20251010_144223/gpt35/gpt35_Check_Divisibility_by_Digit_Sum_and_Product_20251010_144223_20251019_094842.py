class Solution:
    def checkDivisibility(self, n: int):
        digit_sum = 0
        digit_product = 1
        while n > 0:
            digit = n % 10
            digit_sum += digit
            digit_product *= digit
            n //= 10
        
        total = digit_sum + digit_product
        
        return n % total == 0

def main():
    solution = Solution()
    easy_case = 12  # 1 + 2 + 1*2 = 5, 12 % 5 != 0
    medium_case = 36  # 3 + 6 + 3*6 = 27, 36 % 27 != 0
    print(solution.checkDivisibility(easy_case))
    print(solution.checkDivisibility(medium_case))

main()
class Solution:
    def checkDivisibility(self, n):
        digit_sum = 0
        digit_product = 1
        for d in str(n):
            digit = int(d)
            digit_sum += digit
            digit_product *= digit
        total = digit_sum + digit_product
        return n % total == 0

def main():
    solution = Solution()
    easy_case = 12
    medium_case = 123
    print(solution.checkDivisibility(easy_case))  # Expected output: True
    print(solution.checkDivisibility(medium_case))  # Expected output: False

main()
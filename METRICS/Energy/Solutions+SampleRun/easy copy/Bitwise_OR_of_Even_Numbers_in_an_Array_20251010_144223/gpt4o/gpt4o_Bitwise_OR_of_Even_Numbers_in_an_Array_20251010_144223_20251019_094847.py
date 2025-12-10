class Solution:
    def evenNumberBitwiseORs(self, nums):
        result = 0
        for num in nums:
            if num & 1 == 0:
                result |= num
        return result

def main():
    solution = Solution()
    easy_case = [2, 4, 6]
    medium_case = [1, 2, 3, 4, 5, 6]
    print(solution.evenNumberBitwiseORs(easy_case))  # Expected output: 6
    print(solution.evenNumberBitwiseORs(medium_case))  # Expected output: 6

main()
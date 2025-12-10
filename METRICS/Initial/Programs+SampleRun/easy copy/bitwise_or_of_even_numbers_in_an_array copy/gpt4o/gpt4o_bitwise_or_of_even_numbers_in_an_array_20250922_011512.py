class Solution:
    def evenNumberBitwiseORs(self, nums):
        result = 0
        for num in nums:
            if num % 2 == 0:
                result |= num
        return result
def main():
    solution = Solution()
    easy_case = [2, 4, 6]
    medium_case = [1, 2, 3, 4, 5, 6, 7, 8]
    print(solution.evenNumberBitwiseORs(easy_case))
    print(solution.evenNumberBitwiseORs(medium_case))

main()

class Solution:
    def evenNumberBitwiseORs(self, nums):
        result = 0
        for num in nums:
            if num % 2 == 0:
                result |= num
        return result

def main():
    solution = Solution()
    easy_case = [2, 4, 6]
    medium_case = [1, 2, 3, 4, 5, 6, 7, 8]
    print(solution.evenNumberBitwiseORs(easy_case))
    print(solution.evenNumberBitwiseORs(medium_case))

main()
class Solution:
    def transformArray(self, nums):
        nums = [0 if num % 2 == 0 else 1 for num in nums]
        nums.sort()
        return nums

def main():
    solution = Solution()
    easy_case = [1, 2, 3, 4]
    medium_case = [5, 10, 15, 20, 25]
    print(solution.transformArray(easy_case))
    print(solution.transformArray(medium_case))

main()
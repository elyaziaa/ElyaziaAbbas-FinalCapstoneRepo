class Solution:
    def transformArray(self, nums):
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                nums[i] = 0
            else:
                nums[i] = 1
        nums.sort()
        return nums

def main():
    solution = Solution()
    easy_case = [1, 2, 3, 4]
    medium_case = [5, 10, 15, 20, 25]
    print(solution.transformArray(easy_case))
    print(solution.transformArray(medium_case))

main()
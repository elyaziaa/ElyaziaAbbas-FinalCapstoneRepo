class Solution:
    def transformArray(self, nums):
        count_zeros = sum(1 for num in nums if num % 2 == 0)
        return [0] * count_zeros + [1] * (len(nums) - count_zeros)

def main():
    solution = Solution()
    easy_case = [1, 2, 3, 4]
    medium_case = [5, 10, 15, 20, 25, 30]
    print(solution.transformArray(easy_case))
    print(solution.transformArray(medium_case))

main()
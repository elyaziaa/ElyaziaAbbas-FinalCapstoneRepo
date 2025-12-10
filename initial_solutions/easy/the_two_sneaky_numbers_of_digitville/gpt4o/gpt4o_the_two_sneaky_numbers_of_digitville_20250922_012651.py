class Solution:
    def getSneakyNumbers(self, nums):
        count = {}
        sneaky_numbers = []
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        for num, cnt in count.items():
            if cnt == 2:
                sneaky_numbers.append(num)
        return sneaky_numbers
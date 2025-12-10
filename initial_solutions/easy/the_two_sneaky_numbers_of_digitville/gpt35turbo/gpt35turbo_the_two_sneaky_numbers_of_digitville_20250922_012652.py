class Solution:
    def getSneakyNumbers(self, nums):
        seen = set()
        sneaky_numbers = []
        
        for num in nums:
            if num in seen:
                sneaky_numbers.append(num)
            else:
                seen.add(num)
        
        return sneaky_numbers
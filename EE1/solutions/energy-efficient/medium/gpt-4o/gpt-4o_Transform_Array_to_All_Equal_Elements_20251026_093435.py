class Solution:
    def solve(self, nums, k):
        n = len(nums)
        # Count the number of -1's in the array
        count_neg = sum(1 for num in nums if num == -1)
        
        # If the number of -1's is even, we can make all elements equal
        if count_neg % 2 == 0:
            return True
        
        # If the number of -1's is odd, we need at least one operation to make it even
        # Check if we have enough operations to make the number of -1's even
        return k >= 1

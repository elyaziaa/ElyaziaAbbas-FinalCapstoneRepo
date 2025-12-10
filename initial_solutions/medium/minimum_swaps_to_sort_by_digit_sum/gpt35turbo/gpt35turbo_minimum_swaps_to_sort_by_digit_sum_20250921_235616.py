class Solution:
    def minSwaps(self, nums):
        digit_sums = [sum(int(digit) for digit in str(num)) for num in nums]
        sorted_indices = sorted(range(len(nums)), key=lambda x: (digit_sums[x], nums[x]))
        
        swaps = 0
        visited = [False] * len(nums)
        
        for i in range(len(nums)):
            if visited[i] or sorted_indices[i] == i:
                continue
            
            cycle_size = 0
            j = i
            while not visited[j]:
                visited[j] = True
                j = sorted_indices[j]
                cycle_size += 1
            
            swaps += cycle_size - 1
        
        return swaps
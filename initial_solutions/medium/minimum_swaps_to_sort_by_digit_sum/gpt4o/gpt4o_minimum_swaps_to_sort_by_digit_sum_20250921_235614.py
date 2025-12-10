class Solution:
    def minSwaps(self, nums):
        def digit_sum(n):
            return sum(int(d) for d in str(n))
        
        n = len(nums)
        digit_sums = [(digit_sum(num), num, i) for i, num in enumerate(nums)]
        digit_sums.sort(key=lambda x: (x[0], x[1]))
        
        visited = [False] * n
        swaps = 0
        
        for i in range(n):
            if visited[i] or digit_sums[i][2] == i:
                continue
            
            cycle_size = 0
            j = i
            while not visited[j]:
                visited[j] = True
                j = digit_sums[j][2]
                cycle_size += 1
            
            if cycle_size > 0:
                swaps += cycle_size - 1
        
        return swaps
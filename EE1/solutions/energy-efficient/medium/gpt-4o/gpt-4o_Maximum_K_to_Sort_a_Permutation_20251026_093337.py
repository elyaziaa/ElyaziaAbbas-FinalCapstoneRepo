class Solution:
    def solve(self, nums):
        n = len(nums)
        if nums == sorted(nums):
            return 0
        
        max_k = 0
        for i in range(n):
            for j in range(i + 1, n):
                k = nums[i] & nums[j]
                if k > max_k:
                    # Check if we can sort the array with this k
                    visited = [False] * n
                    for x in range(n):
                        if not visited[x]:
                            cycle = []
                            while not visited[x]:
                                cycle.append(x)
                                visited[x] = True
                                x = nums[x]
                            if len(cycle) > 1:
                                for a in cycle:
                                    for b in cycle:
                                        if a != b and (nums[a] & nums[b]) != k:
                                            break
                                    else:
                                        continue
                                    break
                                else:
                                    continue
                                break
                    else:
                        max_k = k
        return max_k

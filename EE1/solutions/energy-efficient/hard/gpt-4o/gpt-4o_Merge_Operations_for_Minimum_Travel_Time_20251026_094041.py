class Solution:
    def solve(self, l, n, k, position, time):
        segments = [(position[i+1] - position[i]) * time[i] for i in range(n-1)]
        merge_costs = [(time[i] + time[i+1]) * (position[i+2] - position[i]) - segments[i] - segments[i+1] for i in range(n-2)]
        
        merge_costs.sort()
        
        return sum(segments) + sum(merge_costs[:k])

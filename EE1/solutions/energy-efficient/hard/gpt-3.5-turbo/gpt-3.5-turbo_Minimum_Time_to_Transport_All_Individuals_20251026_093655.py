class Solution:
    def solve(self, n, k, m, time, mul):
        def dfs(remaining, stage, memo):
            if not remaining:
                return 0
            
            key = (tuple(remaining), stage)
            if key in memo:
                return memo[key]
            
            min_time = float('inf')
            for group in range(1, min(k, len(remaining)) + 1):
                for i in range(len(remaining)):
                    current_group = remaining[i:i+group]
                    next_remaining = remaining[:i] + remaining[i+group:]
                    max_time = max(current_group)
                    new_stage = (stage + int(max_time * mul[stage])) % m
                    time_taken = max_time * mul[stage] + dfs(next_remaining, new_stage, memo)
                    min_time = min(min_time, time_taken)
            
            memo[key] = min_time
            return min_time
        
        memo = {}
        result = dfs(time, 0, memo)
        
        return result if result != float('inf') else -1
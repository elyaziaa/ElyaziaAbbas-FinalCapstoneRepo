class Solution:
    def minTime(self, n, k, m, time, mul):
        from functools import lru_cache
        import math

        @lru_cache(None)
        def dp(mask, stage):
            if mask == (1 << n) - 1:
                return 0

            min_time = float('inf')
            for i in range(n):
                if not (mask & (1 << i)):
                    for j in range(i + 1, n):
                        if not (mask & (1 << j)):
                            group_mask = (1 << i) | (1 << j)
                            if bin(mask | group_mask).count('1') <= k:
                                max_time = max(time[i], time[j])
                                crossing_time = max_time * mul[stage]
                                next_stage = (stage + math.floor(crossing_time)) % m
                                min_time = min(min_time, crossing_time + dp(mask | group_mask, next_stage))

            for i in range(n):
                if not (mask & (1 << i)):
                    max_time = time[i]
                    crossing_time = max_time * mul[stage]
                    next_stage = (stage + math.floor(crossing_time)) % m
                    min_time = min(min_time, crossing_time + dp(mask | (1 << i), next_stage))

            return min_time

        result = dp(0, 0)
        return result if result != float('inf') else -1
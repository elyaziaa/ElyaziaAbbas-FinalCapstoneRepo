class Solution:
    def merge_travel_time(self, l, n, k, position, time):
        while k > 0:
            min_idx = 1
            min_time = time[1] + time[2]
            for i in range(2, n - 1):
                if time[i] + time[i + 1] < min_time:
                    min_time = time[i] + time[i + 1]
                    min_idx = i
            position.pop(min_idx)
            time[min_idx + 1] = min_time
            time.pop(min_idx)
            n -= 1
            k -= 1
        
        total_time = 0
        for i in range(n - 1):
            total_time += (position[i + 1] - position[i]) * time[i]
        
        return total_time

# Sample Test Cases
solution = Solution()
assert solution.merge_travel_time(10, 4, 1, [0, 3, 8, 10], [5, 8, 3, 6]) == 62
assert solution.merge_travel_time(5, 5, 1, [0, 1, 2, 3, 5], [8, 3, 9, 3, 3]) == 34
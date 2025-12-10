class Solution:
    def minTravelTime(self, l, n, k, position, time):
        while k > 0:
            min_idx = 0
            min_time = float('inf')
            for i in range(1, len(time) - 1):
                new_time = time[i] + time[i + 1]
                if new_time < min_time:
                    min_time = new_time
                    min_idx = i
            position.pop(min_idx)
            time[min_idx] = min_time
            time.pop(min_idx + 1)
            k -= 1
        
        total_time = 0
        for i in range(len(position) - 1):
            total_time += (position[i + 1] - position[i]) * time[i]
        
        return total_time
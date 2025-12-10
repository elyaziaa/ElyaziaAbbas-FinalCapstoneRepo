class Solution:
    def buttonWithLongestTime(self, events):
        max_time = events[0][1]
        max_index = events[0][0]
        for i in range(1, len(events)):
            time_diff = events[i][1] - events[i-1][1]
            if time_diff > max_time or (time_diff == max_time and events[i-1][0] < max_index):
                max_time = time_diff
                max_index = events[i-1][0]
        return max_index
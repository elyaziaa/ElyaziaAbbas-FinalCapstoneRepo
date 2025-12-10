class Solution:
    def earliestTime(self, tasks):
        earliest_finish_time = float('inf')
        for s_i, t_i in tasks:
            finish_time = s_i + t_i
            if finish_time < earliest_finish_time:
                earliest_finish_time = finish_time
        return earliest_finish_time
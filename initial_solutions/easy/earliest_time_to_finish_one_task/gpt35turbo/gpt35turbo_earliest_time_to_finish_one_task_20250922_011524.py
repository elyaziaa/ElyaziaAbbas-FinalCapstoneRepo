class Solution:
    def earliestTime(self, tasks):
        earliest = float('inf')
        for task in tasks:
            earliest = min(earliest, task[0] + task[1])
        return earliest
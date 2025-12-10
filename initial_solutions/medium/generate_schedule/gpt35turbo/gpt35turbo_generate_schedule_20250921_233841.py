class Solution:
    def generateSchedule(self, n):
        if n < 2 or n > 50:
            return []
        
        schedule = []
        teams = list(range(n))
        
        for i in range(n-1):
            for j in range(i+1, n):
                schedule.append([teams[i], teams[j]])
                schedule.append([teams[j], teams[i]])
        
        return schedule
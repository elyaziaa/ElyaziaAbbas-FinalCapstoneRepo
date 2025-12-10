class Solution:
    def solve(self, n):
        if n % 2 == 1:
            return []
        
        schedule = []
        teams = list(range(n))
        
        for round in range(n - 1):
            for i in range(n // 2):
                home = teams[i]
                away = teams[n - 1 - i]
                if round % 2 == 0:
                    schedule.append([home, away])
                else:
                    schedule.append([away, home])
            teams = [teams[0]] + teams[-1:] + teams[1:-1]
        
        return schedule

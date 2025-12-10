class Solution:
    def generateSchedule(self, n):
        if n % 2 == 1:
            return []
        
        schedule = []
        rounds = n - 1
        matches_per_round = n // 2
        
        for round in range(rounds):
            for match in range(matches_per_round):
                home = (round + match) % (n - 1)
                away = (n - 1 - match + round) % (n - 1)
                if match == 0:
                    away = n - 1
                schedule.append([home, away])
        
        for round in range(rounds):
            for match in range(matches_per_round):
                home = (round + match) % (n - 1)
                away = (n - 1 - match + round) % (n - 1)
                if match == 0:
                    away = n - 1
                schedule.append([away, home])
        
        return schedule
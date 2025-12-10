class Solution:
    def solve(self, n):
        if n % 2 == 0:
            schedule = []
            teams = list(range(n))
            for i in range(n - 1):
                for j in range(i + 1, n):
                    if (i + j) % 2 == 0:
                        schedule.append([i, j])
            return schedule
        else:
            return []
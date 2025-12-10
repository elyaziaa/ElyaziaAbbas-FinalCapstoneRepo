class Solution:
    def countTrapezoids(self, points):
        MOD = 10**9 + 7
        count = 0
        for i in range(len(points)):
            for j in range(i+1, len(points)):
                for k in range(j+1, len(points)):
                    for l in range(k+1, len(points)):
                        if points[i][1] == points[j][1] and points[k][1] == points[l][1]:
                            count += 1
        return count % MOD
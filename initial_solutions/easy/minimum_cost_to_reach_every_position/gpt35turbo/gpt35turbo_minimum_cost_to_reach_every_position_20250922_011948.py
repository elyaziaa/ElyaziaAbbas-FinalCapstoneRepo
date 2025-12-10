class Solution:
    def minCosts(self, cost):
        n = len(cost)
        answer = [0] * n
        
        for i in range(1, n):
            answer[i] = min(answer[j] + cost[j] for j in range(i))
        
        return answer
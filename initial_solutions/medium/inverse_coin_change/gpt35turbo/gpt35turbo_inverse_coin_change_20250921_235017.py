class Solution:
    def findCoins(self, numWays):
        denominations = []
        
        for i in range(1, len(numWays)):
            if numWays[i] > 0:
                denominations.append(i)
        
        return sorted(denominations) if denominations else []
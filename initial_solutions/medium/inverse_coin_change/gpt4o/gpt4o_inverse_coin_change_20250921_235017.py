class Solution:
    def findCoins(self, numWays):
        n = len(numWays)
        possible_coins = []
        
        for coin in range(1, n + 1):
            dp = [0] * (n + 1)
            dp[0] = 1
            
            for amount in range(coin, n + 1):
                dp[amount] += dp[amount - coin]
            
            if all(dp[i] == numWays[i - 1] for i in range(1, n + 1)):
                possible_coins.append(coin)
        
        return possible_coins
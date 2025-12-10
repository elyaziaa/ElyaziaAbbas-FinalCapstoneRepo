class Solution:
    def maxProfit(self, prices, strategy, k):
        n = len(prices)
        original_profit = sum(strategy[i] * prices[i] for i in range(n))
        
        max_profit = original_profit
        current_loss = 0
        
        for i in range(k):
            if i < k // 2:
                current_loss -= strategy[i] * prices[i]
            else:
                current_loss += prices[i]
        
        max_profit = max(max_profit, original_profit + current_loss)
        
        for i in range(k, n):
            if strategy[i - k] == -1:
                current_loss += prices[i - k]
            if strategy[i - k] == 1:
                current_loss -= prices[i - k]
            
            if strategy[i - k // 2] == -1:
                current_loss -= prices[i - k // 2]
            if strategy[i - k // 2] == 1:
                current_loss += prices[i - k // 2]
            
            current_loss += prices[i]
            
            max_profit = max(max_profit, original_profit + current_loss)
        
        return max_profit
class Solution:
    def winningPlayerCount(self, n, pick):
        from collections import defaultdict
        
        player_colors = defaultdict(lambda: defaultdict(int))
        
        for player, color in pick:
            player_colors[player][color] += 1
        
        winning_count = 0
        
        for player in range(n):
            for color in player_colors[player]:
                if player_colors[player][color] > player:
                    winning_count += 1
                    break
        
        return winning_count
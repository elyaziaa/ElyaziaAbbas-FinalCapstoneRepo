class Solution:
    def winningPlayerCount(self, n, pick):
        count = 0
        for i in range(n):
            color_count = {}
            for player, color in pick:
                if player <= i:
                    if color in color_count:
                        color_count[color] += 1
                    else:
                        color_count[color] = 1
            for color, freq in color_count.items():
                if freq > i:
                    count += 1
                    break
        return count
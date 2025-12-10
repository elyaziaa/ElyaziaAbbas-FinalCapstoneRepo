class Solution:
    def winningPlayer(self, x: int, y: int):
        if x % 2 == 0 or y % 2 == 0:
            return "Alice"
        else:
            return "Bob"
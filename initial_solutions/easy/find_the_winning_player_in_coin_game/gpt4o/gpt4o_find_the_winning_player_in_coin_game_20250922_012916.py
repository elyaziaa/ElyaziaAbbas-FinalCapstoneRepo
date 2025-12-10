class Solution:
    def winningPlayer(self, x, y):
        if x * 75 + y * 10 < 115:
            return "Bob"
        
        if x * 75 + y * 10 == 115:
            return "Alice"
        
        if x == 0:
            return "Bob" if y < 12 else "Alice"
        
        if y < 2:
            return "Bob"
        
        if (x * 75 + y * 10) % 115 == 0:
            return "Bob" if (x * 75 + y * 10) // 115 % 2 == 0 else "Alice"
        
        return "Alice" if (x * 75 + y * 10) // 115 % 2 == 0 else "Bob"

class Solution:
    def solve(self, sx, sy, tx, ty):
        moves = 0
        while tx > sx and ty > sy:
            if tx > ty:
                tx %= ty
            else:
                ty %= tx
            moves += 1
        
        if tx == sx and ty >= sy and (ty - sy) % sx == 0:
            return moves + (ty - sy) // sx
        if ty == sy and tx >= sx and (tx - sx) % sy == 0:
            return moves + (tx - sx) // sy
        
        return -1

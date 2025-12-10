class Solution:
    def minMoves(self, sx, sy, tx, ty):
        moves = 0
        while tx > sx and ty > sy:
            if tx > ty:
                tx -= max(tx, ty)
            else:
                ty -= max(tx, ty)
            moves += 1
        if tx < sx or ty < sy:
            return -1
        if tx == sx:
            if (ty - sy) % sx == 0:
                return moves + (ty - sy) // sx
            else:
                return -1
        if ty == sy:
            if (tx - sx) % sy == 0:
                return moves + (tx - sx) // sy
            else:
                return -1
        return -1
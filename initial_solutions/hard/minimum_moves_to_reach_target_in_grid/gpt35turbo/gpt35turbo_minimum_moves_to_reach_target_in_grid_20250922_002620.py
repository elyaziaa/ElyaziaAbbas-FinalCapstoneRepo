class Solution:
    def minMoves(self, sx, sy, tx, ty):
        while tx > sx and ty > sy:
            if tx > ty:
                tx %= ty
            else:
                ty %= tx
        if sx == tx and sy <= ty and (ty - sy) % sx == 0:
            return (ty - sy) // sx
        if sy == ty and sx <= tx and (tx - sx) % sy == 0:
            return (tx - sx) // sy
        return -1
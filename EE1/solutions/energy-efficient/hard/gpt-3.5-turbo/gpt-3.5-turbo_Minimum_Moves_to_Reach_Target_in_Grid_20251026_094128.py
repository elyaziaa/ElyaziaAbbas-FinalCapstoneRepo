class Solution:
    def minMoves(self, sx: int, sy: int, tx: int, ty: int) -> int:
        while tx > sx and ty > sy:
            if tx > ty:
                tx %= ty
            else:
                ty %= tx
        if tx < sx or ty < sy:
            return -1
        if tx == sx:
            return (ty - sy) // tx
        return (tx - sx) // ty + self.minMoves(sx, sy, tx, ty)
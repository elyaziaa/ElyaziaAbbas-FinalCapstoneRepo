class Solution:
    def canAliceWin(self, n):
        if n < 10:
            return False
        turn = 10
        while n >= turn:
            n -= turn
            turn -= 1
            if turn == 0:
                turn = 1
        return n == 0 or turn > n
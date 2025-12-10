class Solution:
    def canAliceWin(self, n: int):
        if n % 11 == 1:
            return False
        else:
            return True
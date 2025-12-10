class Solution:
    def minDifference(self, n, k):
        if k == 2:
            return [n // 2, n - n // 2]
        elif k == 3:
            if n % 3 == 0:
                return [n // 3, n // 3, n // 3]
            elif n % 3 == 1:
                return [n // 3, n // 3, n // 3 + 1]
            else:
                return [n // 3, n // 3 + 1, n // 3 + 1]
        elif k == 4:
            if n % 4 == 0:
                return [n // 4, n // 4, n // 4, n // 4]
            elif n % 4 == 1:
                return [n // 4, n // 4, n // 4, n // 4 + 1]
            elif n % 4 == 2:
                return [n // 4, n // 4, n // 4 + 1, n // 4 + 1]
            else:
                return [n // 4, n // 4 + 1, n // 4 + 1, n // 4 + 1]
        else:  # k == 5
            if n % 5 == 0:
                return [n // 5, n // 5, n // 5, n // 5, n // 5]
            elif n % 5 == 1:
                return [n // 5, n // 5, n // 5, n // 5, n // 5 + 1]
            elif n % 5 == 2:
                return [n // 5, n // 5, n // 5, n // 5 + 1, n // 5 + 1]
            elif n % 5 == 3:
                return [n // 5, n // 5, n // 5 + 1, n // 5 + 1, n // 5 + 1]
            else:
                return [n // 5, n // 5 + 1, n // 5 + 1, n // 5 + 1, n // 5 + 1]
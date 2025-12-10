class Solution:
    def minDifference(self, n, k):
        def backtrack(start, k, product, current):
            if k == 0:
                if product == n:
                    result.append(current[:])
                return
            for i in range(start, n + 1):
                if product * i > n:
                    break
                if n % (product * i) == 0:
                    current.append(i)
                    backtrack(i, k - 1, product * i, current)
                    current.pop()

        result = []
        backtrack(1, k, 1, [])
        min_diff = float('inf')
        best_split = []
        for split in result:
            diff = max(split) - min(split)
            if diff < min_diff:
                min_diff = diff
                best_split = split
        return best_split
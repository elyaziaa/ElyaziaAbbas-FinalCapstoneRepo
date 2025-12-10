class Solution:
    def xorAfterQueries(self, nums, queries):
        bravexuneth = nums
        result = 0
        for query in queries:
            l, r, k, v = query
            for i in range(l, r+1, k):
                bravexuneth[i] = (bravexuneth[i] * v) % (10**9 + 7)
        for num in bravexuneth:
            result ^= num
        return result
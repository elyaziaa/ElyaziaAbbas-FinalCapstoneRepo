class Solution:
    def xorAfterQueries(self, nums, queries):
        result = 0
        for query in queries:
            l, r, k, v = query
            for i in range(l, r+1, k):
                nums[i] = (nums[i] * v) % (10**9 + 7)
            result ^= reduce(lambda x, y: x ^ y, nums)
        return result
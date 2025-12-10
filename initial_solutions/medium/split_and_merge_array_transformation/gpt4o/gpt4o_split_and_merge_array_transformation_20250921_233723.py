class Solution:
    def minSplitMerge(self, nums1, nums2):
        n = len(nums1)
        dp = [[0] * (n + 1) for _ in range(n + 1)]
        
        for i in range(n):
            for j in range(n):
                if nums1[i] == nums2[j]:
                    dp[i + 1][j + 1] = dp[i][j] + 1
                else:
                    dp[i + 1][j + 1] = max(dp[i + 1][j], dp[i][j + 1])
        
        lcs_length = dp[n][n]
        return n - lcs_length
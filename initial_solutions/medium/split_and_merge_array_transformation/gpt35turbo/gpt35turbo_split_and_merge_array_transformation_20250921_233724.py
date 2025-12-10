class Solution:
    def minSplitMerge(self, nums1, nums2):
        def helper(nums1, nums2):
            if nums1 == nums2:
                return 0
            n = len(nums1)
            for i in range(n):
                for j in range(i, n):
                    new_nums1 = nums1[:i] + nums1[j+1:]
                    for k in range(n):
                        new_nums1 = new_nums1[:k] + nums1[i:j+1] + new_nums1[k:]
                        if helper(new_nums1, nums2) == 0:
                            return 1
            return float('inf')
        
        return helper(nums1, nums2)
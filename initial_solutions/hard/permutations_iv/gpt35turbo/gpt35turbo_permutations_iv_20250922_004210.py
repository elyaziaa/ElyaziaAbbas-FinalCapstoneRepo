class Solution:
    def permute(self, n, k):
        def backtrack(nums, path, odd, even):
            if len(path) == len(nums):
                res.append(path[:])
                return
            for i in range(len(nums)):
                if nums[i] not in path:
                    if nums[i] % 2 == 0 and even > 0:
                        path.append(nums[i])
                        backtrack(nums, path, odd, even - 1)
                        path.pop()
                    elif nums[i] % 2 != 0 and odd > 0:
                        path.append(nums[i])
                        backtrack(nums, path, odd - 1, even)
                        path.pop()
        
        res = []
        nums = [i for i in range(1, n + 1)]
        backtrack(nums, [], n // 2, (n + 1) // 2)
        
        if k > len(res):
            return []
        return res[k - 1]
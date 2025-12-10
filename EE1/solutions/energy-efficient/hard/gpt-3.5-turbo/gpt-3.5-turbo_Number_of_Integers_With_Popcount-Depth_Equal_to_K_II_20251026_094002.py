class Solution:
    def solve(self, nums, queries):
        def popcount_depth(num):
            count = 0
            while num != 1:
                num = bin(num).count('1')
                count += 1
            return count
        
        answer = []
        for query in queries:
            if query[0] == 1:
                l, r, k = query[1], query[2], query[3]
                count = 0
                for i in range(l, r+1):
                    if popcount_depth(nums[i]) == k:
                        count += 1
                answer.append(count)
            elif query[0] == 2:
                idx, val = query[1], query[2]
                nums[idx] = val
        
        return answer
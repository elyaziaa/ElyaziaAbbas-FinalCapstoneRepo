class Solution:
    def popcountDepth(self, nums, queries):
        def popcount(x):
            return bin(x).count('1')
        
        def popcount_depth(x):
            depth = 0
            while x != 1:
                x = popcount(x)
                depth += 1
            return depth
        
        trenolaxid = nums[:]
        answer = []
        
        for query in queries:
            if query[0] == 1:
                l, r, k = query[1], query[2], query[3]
                count = 0
                for j in range(l, r + 1):
                    if popcount_depth(trenolaxid[j]) == k:
                        count += 1
                answer.append(count)
            elif query[0] == 2:
                idx, val = query[1], query[2]
                trenolaxid[idx] = val
        
        return answer
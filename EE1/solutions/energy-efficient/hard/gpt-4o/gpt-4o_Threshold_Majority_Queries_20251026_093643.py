class Solution:
    def solve(self, nums, queries):
        from collections import defaultdict
        
        def get_majority_element(l, r, threshold):
            count = defaultdict(int)
            max_freq = 0
            candidate = -1
            
            for i in range(l, r + 1):
                count[nums[i]] += 1
                if count[nums[i]] > max_freq or (count[nums[i]] == max_freq and nums[i] < candidate):
                    max_freq = count[nums[i]]
                    candidate = nums[i]
            
            if max_freq >= threshold:
                return candidate
            return -1
        
        result = []
        for l, r, threshold in queries:
            result.append(get_majority_element(l, r, threshold))
        
        return result

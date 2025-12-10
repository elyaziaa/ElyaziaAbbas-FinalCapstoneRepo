class Solution:
    def solve(self, nums, queries):
        def find_majority(arr, l, r, threshold):
            freq = {}
            for i in range(l, r+1):
                if arr[i] in freq:
                    freq[arr[i]] += 1
                else:
                    freq[arr[i]] = 1
            
            max_freq = 0
            majority = -1
            for key, value in freq.items():
                if value >= threshold and value > max_freq:
                    max_freq = value
                    majority = key
            
            return majority
        
        ans = []
        for query in queries:
            l, r, threshold = query
            majority = find_majority(nums, l, r, threshold)
            ans.append(majority)
        
        return ans
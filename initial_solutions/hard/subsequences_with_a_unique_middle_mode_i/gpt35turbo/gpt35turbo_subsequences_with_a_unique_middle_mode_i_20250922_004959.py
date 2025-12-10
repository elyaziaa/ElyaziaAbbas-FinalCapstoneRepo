class Solution:
    def subsequencesWithMiddleMode(self, nums):
        MOD = 10**9 + 7
        count = 0
        
        def unique_mode(arr):
            freq = {}
            for num in arr:
                freq[num] = freq.get(num, 0) + 1
            max_freq = max(freq.values())
            return list(filter(lambda x: freq[x] == max_freq, freq.keys()))
        
        def backtrack(subseq, start):
            nonlocal count
            if len(subseq) == 5:
                if len(unique_mode(subseq[1:4])) == 1:
                    count = (count + 1) % MOD
                return
            for i in range(start, len(nums)):
                backtrack(subseq + [nums[i]], i + 1)
        
        backtrack([], 0)
        return count
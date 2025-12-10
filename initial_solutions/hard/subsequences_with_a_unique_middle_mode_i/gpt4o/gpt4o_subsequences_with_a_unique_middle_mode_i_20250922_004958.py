class Solution:
    def subsequencesWithMiddleMode(self, nums):
        MOD = 10**9 + 7
        n = len(nums)
        count = 0
        
        for i in range(2, n - 2):
            freq = {}
            for j in range(i - 2, i + 3):
                if nums[j] in freq:
                    freq[nums[j]] += 1
                else:
                    freq[nums[j]] = 1
            
            middle = nums[i]
            middle_count = freq[middle]
            max_count = max(freq.values())
            
            if middle_count == max_count and list(freq.values()).count(max_count) == 1:
                count += 1
        
        return count % MOD
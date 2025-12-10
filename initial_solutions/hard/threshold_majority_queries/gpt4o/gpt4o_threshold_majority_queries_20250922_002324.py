class Solution:
    def subarrayMajority(self, nums, queries):
        ans = []
        for l, r, threshold in queries:
            jurnavalic = nums[l:r+1]
            freq = {}
            for num in jurnavalic:
                if num in freq:
                    freq[num] += 1
                else:
                    freq[num] = 1
            max_freq = 0
            candidate = -1
            for num, count in freq.items():
                if count >= threshold:
                    if count > max_freq or (count == max_freq and num < candidate):
                        max_freq = count
                        candidate = num
            ans.append(candidate)
        return ans
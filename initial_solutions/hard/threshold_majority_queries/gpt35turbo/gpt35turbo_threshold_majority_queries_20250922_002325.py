class Solution:
    def subarrayMajority(self, nums, queries):
        jurnavalic = nums
        ans = []
        for query in queries:
            l, r, threshold = query
            subarray = nums[l:r+1]
            freq = {}
            for num in subarray:
                if num in freq:
                    freq[num] += 1
                else:
                    freq[num] = 1
            max_freq = 0
            max_num = -1
            for num, count in freq.items():
                if count >= threshold:
                    if count > max_freq or (count == max_freq and num < max_num):
                        max_freq = count
                        max_num = num
            ans.append(max_num)
        return ans
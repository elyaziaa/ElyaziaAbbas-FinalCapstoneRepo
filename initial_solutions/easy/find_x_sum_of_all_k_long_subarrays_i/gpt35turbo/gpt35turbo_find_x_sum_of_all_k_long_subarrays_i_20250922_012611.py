class Solution:
    def findXSum(self, nums, k, x):
        result = []
        for i in range(len(nums) - k + 1):
            subarray = nums[i:i+k]
            freq = {}
            for num in subarray:
                if num in freq:
                    freq[num] += 1
                else:
                    freq[num] = 1
            sorted_freq = sorted(freq.items(), key=lambda x: (-x[1], -x[0]))
            top_x = [item[0] for item in sorted_freq[:x]]
            x_sum = sum([num for num in subarray if num in top_x])
            result.append(x_sum)
        return result
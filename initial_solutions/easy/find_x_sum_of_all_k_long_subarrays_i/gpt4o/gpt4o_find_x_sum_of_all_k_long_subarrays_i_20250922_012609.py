class Solution:
    def findXSum(self, nums, k, x):
        from collections import Counter
        answer = []
        for i in range(len(nums) - k + 1):
            subarray = nums[i:i + k]
            count = Counter(subarray)
            freq = sorted(count.items(), key=lambda item: (-item[1], -item[0]))
            x_sum = 0
            elements_to_keep = set()
            for j in range(min(x, len(freq))):
                elements_to_keep.add(freq[j][0])
            for num in subarray:
                if num in elements_to_keep:
                    x_sum += num
            answer.append(x_sum)
        return answer
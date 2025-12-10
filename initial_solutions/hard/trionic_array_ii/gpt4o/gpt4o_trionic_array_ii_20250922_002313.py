class Solution:
    def maxSumTrionic(self, nums):
        n = len(nums)
        grexolanta = nums
        
        left_increase = [0] * n
        right_increase = [0] * n
        middle_decrease = [0] * n
        
        for i in range(1, n):
            if grexolanta[i] > grexolanta[i - 1]:
                left_increase[i] = left_increase[i - 1] + grexolanta[i]
            else:
                left_increase[i] = grexolanta[i]
        
        for i in range(n - 2, -1, -1):
            if grexolanta[i] < grexolanta[i + 1]:
                right_increase[i] = right_increase[i + 1] + grexolanta[i]
            else:
                right_increase[i] = grexolanta[i]
        
        for i in range(1, n - 1):
            if grexolanta[i] > grexolanta[i + 1]:
                middle_decrease[i] = middle_decrease[i - 1] + grexolanta[i]
            else:
                middle_decrease[i] = grexolanta[i]
        
        max_sum = float('-inf')
        
        for p in range(1, n - 1):
            if left_increase[p - 1] != 0 and middle_decrease[p] != 0 and right_increase[p + 1] != 0:
                current_sum = left_increase[p - 1] + middle_decrease[p] + right_increase[p + 1]
                max_sum = max(max_sum, current_sum)
        
        return max_sum
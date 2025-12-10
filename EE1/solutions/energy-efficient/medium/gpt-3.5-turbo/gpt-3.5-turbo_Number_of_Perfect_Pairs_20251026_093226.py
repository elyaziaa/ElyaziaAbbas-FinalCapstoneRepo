class Solution:
    def solve(self, nums):
        count = 0
        num_count = {}
        
        for num in nums:
            for key in num_count:
                a, b = key, num
                diff = abs(a - b)
                sum_val = abs(a + b)
                min_val = min(diff, sum_val)
                max_val = max(diff, sum_val)
                
                if min_val <= min(abs(a), abs(b)) and max_val >= max(abs(a), abs(b)):
                    count += num_count[key]
            
            num_count[num] = num_count.get(num, 0) + 1
        
        return count
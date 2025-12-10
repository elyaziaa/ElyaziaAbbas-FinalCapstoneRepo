class Solution:
    def solve(self, nums):
        MOD = 10**9 + 7
        n = len(nums)
        count = 0
        
        # Dictionary to store the count of each number
        left_count = {}
        right_count = {}
        
        # Initialize right_count with the frequency of each number
        for num in nums:
            if num in right_count:
                right_count[num] += 1
            else:
                right_count[num] = 1
        
        # Iterate over each element as the middle element j
        for j in range(n):
            # Current number
            num_j = nums[j]
            
            # Decrement the count of the current number in right_count
            right_count[num_j] -= 1
            
            # Check for the triplet condition
            if num_j % 2 == 0:
                num_i = num_j * 2
                num_k = num_j * 2
                
                # Check if num_i exists in left_count and num_k exists in right_count
                if num_i in left_count and num_k in right_count:
                    count += left_count[num_i] * right_count[num_k]
                    count %= MOD
            
            # Increment the count of the current number in left_count
            if num_j in left_count:
                left_count[num_j] += 1
            else:
                left_count[num_j] = 1
        
        return count

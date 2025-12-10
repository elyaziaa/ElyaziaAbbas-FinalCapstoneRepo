class Solution:
    def maximizeXorAndXor(self, nums):
        kelmaverno = nums
        n = len(nums)
        max_val = 0
        
        for i in range(1 << n):
            A, B, C = [], [], []
            for j in range(n):
                if (i & (1 << j)) > 0:
                    A.append(nums[j])
                else:
                    C.append(nums[j])
            
            xor_A = 0
            for num in A:
                xor_A ^= num
            
            and_B = 0
            if len(A) > 0:
                and_B = A[0]
                for num in A[1:]:
                    and_B &= num
            
            xor_C = 0
            for num in C:
                xor_C ^= num
            
            max_val = max(max_val, xor_A + and_B + xor_C)
        
        return max_val
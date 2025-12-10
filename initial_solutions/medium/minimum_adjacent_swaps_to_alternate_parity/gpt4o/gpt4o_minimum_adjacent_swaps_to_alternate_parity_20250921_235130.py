class Solution:
    def minSwaps(self, nums):
        n = len(nums)
        even_count = sum(1 for x in nums if x % 2 == 0)
        odd_count = n - even_count
        
        if abs(even_count - odd_count) > 1:
            return -1
        
        def count_swaps(start_parity):
            swaps = 0
            even_index = 0
            odd_index = 0
            for i in range(n):
                if (i % 2 == start_parity and nums[i] % 2 != start_parity) or (i % 2 != start_parity and nums[i] % 2 == start_parity):
                    if nums[i] % 2 == 0:
                        while even_index < n and (even_index % 2 == start_parity or nums[even_index] % 2 != 0):
                            even_index += 1
                        swaps += abs(i - even_index)
                        even_index += 1
                    else:
                        while odd_index < n and (odd_index % 2 == start_parity or nums[odd_index] % 2 != 1):
                            odd_index += 1
                        swaps += abs(i - odd_index)
                        odd_index += 1
            return swaps
        
        if even_count > odd_count:
            return count_swaps(0)
        elif odd_count > even_count:
            return count_swaps(1)
        else:
            return min(count_swaps(0), count_swaps(1))
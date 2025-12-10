class Solution:
    def solve(self, nums):
        even_indices = []
        odd_indices = []
        
        for i, num in enumerate(nums):
            if num % 2 == 0:
                even_indices.append(i)
            else:
                odd_indices.append(i)
        
        n = len(nums)
        if abs(len(even_indices) - len(odd_indices)) > 1:
            return -1
        
        def calculate_swaps(even_first):
            swaps = 0
            even_pos = 0
            odd_pos = 0
            for i in range(n):
                if even_first:
                    if i % 2 == 0:
                        swaps += abs(even_indices[even_pos] - i)
                        even_pos += 1
                    else:
                        swaps += abs(odd_indices[odd_pos] - i)
                        odd_pos += 1
                else:
                    if i % 2 == 0:
                        swaps += abs(odd_indices[odd_pos] - i)
                        odd_pos += 1
                    else:
                        swaps += abs(even_indices[even_pos] - i)
                        even_pos += 1
            return swaps
        
        if len(even_indices) > len(odd_indices):
            return calculate_swaps(True)
        elif len(odd_indices) > len(even_indices):
            return calculate_swaps(False)
        else:
            return min(calculate_swaps(True), calculate_swaps(False))

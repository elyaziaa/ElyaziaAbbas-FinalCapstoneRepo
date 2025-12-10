class Solution:
    def solve(self, n, k):
        def factorial(n):
            if n == 0:
                return 1
            return n * factorial(n - 1)
        
        def find_kth_permutation(n, k, nums):
            if n == 0:
                return []
            
            total_permutations = factorial(n - 1)
            first_num_index = (k - 1) // total_permutations
            first_num = nums.pop(first_num_index)
            remaining_k = k - first_num_index * total_permutations
            
            if n % 2 == 0:
                if first_num % 2 == 0:
                    first_num += 1
                else:
                    first_num -= 1
            
            return [first_num] + find_kth_permutation(n - 1, remaining_k, nums)
        
        nums = [i for i in range(1, n + 1)]
        permutations = find_kth_permutation(n, k, nums)
        
        return permutations
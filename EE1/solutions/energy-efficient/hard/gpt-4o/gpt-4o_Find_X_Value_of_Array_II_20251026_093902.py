class Solution:
    def solve(self, nums, k, queries):
        def mod_product(nums, start, k):
            mod_count = [0] * k
            current_product_mod = 1
            for num in nums[start:]:
                current_product_mod = (current_product_mod * num) % k
                mod_count[current_product_mod] += 1
            mod_count[1] += 1  # Include the empty suffix
            return mod_count

        results = []
        for index, value, start, x in queries:
            original_value = nums[index]
            nums[index] = value
            mod_count = mod_product(nums, start, k)
            results.append(mod_count[x])
            nums[index] = original_value  # Restore the original value for the next query

        return results

class Solution:
    def resultArray(self, nums, k, queries):
        def mod_product(arr, k):
            mod = 1
            for num in arr:
                mod = (mod * num) % k
            return mod

        def count_x_value(nums, start, x, k):
            suffix_mod = mod_product(nums[start:], k)
            count = 0
            current_mod = 1
            for i in range(len(nums) - 1, start - 1, -1):
                if (suffix_mod * current_mod) % k == x:
                    count += 1
                current_mod = (current_mod * nums[i]) % k
            return count

        result = []
        for index, value, start, x in queries:
            nums[index] = value
            result.append(count_x_value(nums, start, x, k))
        return result
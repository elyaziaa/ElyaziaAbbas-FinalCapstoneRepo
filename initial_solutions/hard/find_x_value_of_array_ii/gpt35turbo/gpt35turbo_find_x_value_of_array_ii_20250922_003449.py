class Solution:
    def resultArray(self, nums, k, queries):
        result = []
        for query in queries:
            index_i, value_i, start_i, x_i = query
            nums[index_i] = value_i
            remaining_product = 1
            for num in nums[start_i:]:
                remaining_product *= num
            result.append(remaining_product % k)
        return result
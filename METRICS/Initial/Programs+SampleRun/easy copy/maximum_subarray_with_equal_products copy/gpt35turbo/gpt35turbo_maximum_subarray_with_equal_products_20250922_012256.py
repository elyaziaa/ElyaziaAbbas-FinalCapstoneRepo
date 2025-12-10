class Solution:
    def maxLength(self, nums):
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a
        
        def lcm(a, b):
            return a * b // gcd(a, b)
        
        def is_product_equivalent(arr):
            product = 1
            for num in arr:
                product *= num
            gcd_val = arr[0]
            lcm_val = arr[0]
            for num in arr[1:]:
                gcd_val = gcd(gcd_val, num)
                lcm_val = lcm(lcm_val, num)
            return product == gcd_val * lcm_val
        
        max_length = 0
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                if is_product_equivalent(nums[i:j+1]):
                    max_length = max(max_length, j - i + 1)
        
        return max_length

def main():
    solution = Solution()
    easy_case = [1, 2, 3]
    medium_case = [2, 4, 6, 8, 10]
    print(solution.maxLength(easy_case))
    print(solution.maxLength(medium_case))

main()
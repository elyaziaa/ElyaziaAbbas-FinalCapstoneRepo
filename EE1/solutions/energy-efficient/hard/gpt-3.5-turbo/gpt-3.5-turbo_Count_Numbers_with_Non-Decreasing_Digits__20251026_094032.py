class Solution:
    def countNonDecreasing(self, l: str, r: str, b: int) -> int:
        MOD = 10**9 + 7
        
        def countNonDecreasingHelper(num_str, prev_digit, index, is_limited):
            if index == len(num_str):
                return 1
            
            count = 0
            upper_limit = int(num_str[index]) if is_limited else b - 1
            
            for digit in range(upper_limit + 1):
                if digit >= prev_digit:
                    count += countNonDecreasingHelper(num_str, digit, index + 1, is_limited and digit == upper_limit)
            
            return count
        
        def countNonDecreasingNums(num_str):
            count = 0
            for start_digit in range(1, b):
                count += countNonDecreasingHelper(num_str, start_digit, 1, num_str[0] == str(start_digit))
            return count
        
        count_r = countNonDecreasingNums(r)
        count_l = countNonDecreasingNums(str(int(l) - 1)) if int(l) > 1 else 0
        
        return (count_r - count_l) % MOD
class Solution:
    def specialPalindrome(self, n: int):
        def is_special(num):
            count = {}
            num_str = str(num)
            for digit in num_str:
                if digit in count:
                    count[digit] += 1
                else:
                    count[digit] = 1
            if all(count[digit] == int(digit) for digit in count) and num_str == num_str[::-1]:
                return True
            return False
        
        n += 1
        while not is_special(n):
            n += 1
        
        return n
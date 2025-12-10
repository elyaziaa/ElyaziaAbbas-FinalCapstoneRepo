class Solution:
    def countSubstrings(self, s):
        n = len(s)
        count = 0
        for i in range(n):
            last_digit = int(s[i])
            if last_digit == 0:
                continue
            num = 0
            for j in range(i, n):
                num = num * 10 + int(s[j])
                if num % last_digit == 0:
                    count += 1
        return count
class Solution:
    def countPalindromicNumbers(self, n):
        if n == 0:
            return 1
        
        count = 0
        for i in range(1, n+1):
            binary = bin(i)[2:]
            if binary == binary[::-1]:
                count += 1
        
        return count
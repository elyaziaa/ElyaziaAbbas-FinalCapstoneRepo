class Solution:
    def countBinaryPalindromes(self, n: int):
        count = 1 if n >= 0 else 0
        for i in range(1, n + 1):
            binary = bin(i)[2:]
            if binary == binary[::-1]:
                count += 1
        return count
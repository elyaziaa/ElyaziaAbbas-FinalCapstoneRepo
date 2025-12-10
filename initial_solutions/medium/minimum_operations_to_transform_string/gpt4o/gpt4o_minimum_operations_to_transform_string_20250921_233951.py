class Solution:
    def minOperations(self, s):
        operations = 0
        for char in s:
            if char != 'a':
                operations += (ord('a') - ord(char)) % 26
        return operations
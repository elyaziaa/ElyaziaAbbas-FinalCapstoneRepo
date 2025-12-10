class Solution:
    def reverseDegree(self, s):
        reverse_degree = 0
        for i, char in enumerate(s):
            reverse_index = 26 - (ord(char) - ord('a'))
            position = i + 1
            reverse_degree += reverse_index * position
        return reverse_degree
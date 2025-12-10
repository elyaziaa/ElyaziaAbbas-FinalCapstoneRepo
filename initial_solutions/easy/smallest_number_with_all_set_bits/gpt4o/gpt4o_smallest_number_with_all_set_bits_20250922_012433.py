class Solution:
    def smallestNumber(self, n):
        length = n.bit_length()
        return (1 << length) - 1 if n != (1 << length) - 1 else n
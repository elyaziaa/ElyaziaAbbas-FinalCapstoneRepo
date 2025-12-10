class Solution:
    def smallestNumber(self, n):
        if n & (n + 1) == 0:
            return n
        else:
            return (1 << (n.bit_length())) - 1
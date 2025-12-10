class Solution:
    def solve(self, s):
        n = len(s)
        if n == 0:
            return 0
        
        # Augment the string
        s = '1' + s + '1'
        
        # Find all blocks of '1's and '0's
        blocks = []
        current_char = s[0]
        current_length = 1
        
        for i in range(1, len(s)):
            if s[i] == current_char:
                current_length += 1
            else:
                blocks.append((current_char, current_length))
                current_char = s[i]
                current_length = 1
        
        # Add the last block
        blocks.append((current_char, current_length))
        
        # Calculate the total number of '1's without any trade
        total_ones = sum(length for char, length in blocks if char == '1')
        
        # Try to maximize the number of '1's by trading
        max_ones = total_ones
        for i in range(1, len(blocks) - 1):
            if blocks[i][0] == '1' and blocks[i-1][0] == '0' and blocks[i+1][0] == '0':
                # Trade the current block of '1's with the surrounding '0's
                trade_gain = blocks[i-1][1] + blocks[i+1][1] - blocks[i][1]
                max_ones = max(max_ones, total_ones + trade_gain)
        
        return max_ones

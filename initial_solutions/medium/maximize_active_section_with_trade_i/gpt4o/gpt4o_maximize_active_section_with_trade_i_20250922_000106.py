class Solution:
    def maxActiveSectionsAfterTrade(self, s):
        n = len(s)
        if n == 0:
            return 0
        
        # Augment the string
        t = '1' + s + '1'
        
        # Find all blocks of '1's and '0's
        blocks = []
        current_char = t[0]
        current_length = 1
        
        for i in range(1, len(t)):
            if t[i] == current_char:
                current_length += 1
            else:
                blocks.append((current_char, current_length))
                current_char = t[i]
                current_length = 1
        
        blocks.append((current_char, current_length))
        
        # Calculate the initial number of '1's in the original string
        initial_active = sum(length for char, length in blocks if char == '1') - 2
        
        # Try to perform the optimal trade
        max_active = initial_active
        for i in range(1, len(blocks) - 1):
            if blocks[i][0] == '1' and blocks[i-1][0] == '0' and blocks[i+1][0] == '0':
                # Calculate the potential gain from trading this block
                gain = blocks[i+1][1] - blocks[i][1]
                max_active = max(max_active, initial_active + gain)
        
        return max_active
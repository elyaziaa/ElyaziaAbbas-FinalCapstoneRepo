class Solution:
    def solve(self, s, queries):
        n = len(s)
        results = []
        
        for l, r in queries:
            # Augment the substring with '1' at both ends
            t = '1' + s[l:r+1] + '1'
            
            # Calculate the number of '1's in the original substring
            original_ones = t.count('1') - 2
            
            # Find the maximum number of '0's surrounded by '1's
            max_zero_block = 0
            current_zero_block = 0
            inside_one_block = False
            
            for char in t:
                if char == '1':
                    if inside_one_block:
                        max_zero_block = max(max_zero_block, current_zero_block)
                    current_zero_block = 0
                    inside_one_block = True
                else:
                    if inside_one_block:
                        current_zero_block += 1
            
            # The maximum active sections after trade
            max_active_sections = original_ones + max_zero_block
            results.append(max_active_sections)
        
        return results

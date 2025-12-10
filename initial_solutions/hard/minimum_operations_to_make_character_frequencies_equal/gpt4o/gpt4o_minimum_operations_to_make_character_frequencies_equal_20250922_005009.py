class Solution:
    def makeStringGood(self, s):
        from collections import Counter
        freq = Counter(s)
        freq_values = list(freq.values())
        max_freq = max(freq_values)
        min_operations = float('inf')
        
        for target in range(1, max_freq + 1):
            operations = 0
            for count in freq_values:
                if count < target:
                    operations += target - count
                elif count > target:
                    operations += count - target
            min_operations = min(min_operations, operations)
        
        return min_operations
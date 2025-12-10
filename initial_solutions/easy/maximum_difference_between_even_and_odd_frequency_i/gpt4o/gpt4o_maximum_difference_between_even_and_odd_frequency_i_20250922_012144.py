class Solution:
    def maxDifference(self, s: str):
        from collections import Counter
        freq = Counter(s)
        max_odd = float('-inf')
        min_even = float('inf')
        
        for char, count in freq.items():
            if count % 2 == 1:
                max_odd = max(max_odd, count)
            else:
                min_even = min(min_even, count)
        
        return max_odd - min_even
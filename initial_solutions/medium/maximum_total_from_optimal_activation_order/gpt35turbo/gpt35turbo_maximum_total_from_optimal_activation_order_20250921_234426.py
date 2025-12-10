class Solution:
    def maxTotal(self, value, limit):
        n = len(value)
        value_limit_pairs = [(value[i], limit[i]) for i in range(n)]
        value_limit_pairs.sort(key=lambda x: x[1])
        
        total = 0
        active = []
        
        for val, lim in value_limit_pairs:
            active.append(val)
            total += val
            
            while len(active) > lim:
                min_val = min(active)
                total -= min_val
                active.remove(min_val)
        
        return total
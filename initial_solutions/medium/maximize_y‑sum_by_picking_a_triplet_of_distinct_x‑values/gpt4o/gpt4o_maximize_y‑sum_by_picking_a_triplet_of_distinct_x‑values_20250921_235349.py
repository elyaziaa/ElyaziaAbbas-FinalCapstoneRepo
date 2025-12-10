class Solution:
    def maxSumDistinctTriplet(self, x, y):
        from collections import defaultdict
        value_map = defaultdict(list)
        
        for i in range(len(x)):
            value_map[x[i]].append(y[i])
        
        if len(value_map) < 3:
            return -1
        
        max_values = []
        
        for key in value_map:
            value_map[key].sort(reverse=True)
            max_values.append((value_map[key][0], key))
        
        max_values.sort(reverse=True, key=lambda item: item[0])
        
        max_sum = -1
        for i in range(len(max_values) - 2):
            for j in range(i + 1, len(max_values) - 1):
                for k in range(j + 1, len(max_values)):
                    if max_values[i][1] != max_values[j][1] and max_values[j][1] != max_values[k][1] and max_values[k][1] != max_values[i][1]:
                        current_sum = max_values[i][0] + max_values[j][0] + max_values[k][0]
                        max_sum = max(max_sum, current_sum)
                        break
        
        return max_sum
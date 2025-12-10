class Solution:
    def maximumWeight(self, intervals):
        intervals = sorted((l, r, w, i) for i, (l, r, w) in enumerate(intervals))
        
        def can_add(selected, new_interval):
            for l, r, _, _ in selected:
                if not (new_interval[0] > r or new_interval[1] < l):
                    return False
            return True
        
        def dfs(index, selected, current_weight):
            if len(selected) == 4 or index == len(intervals):
                return current_weight, [i for _, _, _, i in selected]
            
            max_weight, best_selection = dfs(index + 1, selected, current_weight)
            
            if can_add(selected, intervals[index]):
                new_weight, new_selection = dfs(index + 1, selected + [intervals[index]], current_weight + intervals[index][2])
                if new_weight > max_weight or (new_weight == max_weight and new_selection < best_selection):
                    max_weight, best_selection = new_weight, new_selection
            
            return max_weight, best_selection
        
        return dfs(0, [], 0)[1]
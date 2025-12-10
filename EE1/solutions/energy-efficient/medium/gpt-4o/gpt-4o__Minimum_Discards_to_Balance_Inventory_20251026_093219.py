class Solution:
    def solve(self, arrivals, w, m):
        from collections import defaultdict, deque
        
        discard_count = 0
        count_map = defaultdict(int)
        window = deque()
        
        for i, item in enumerate(arrivals):
            window.append(item)
            count_map[item] += 1
            
            if len(window) > w:
                removed_item = window.popleft()
                count_map[removed_item] -= 1
                if count_map[removed_item] == 0:
                    del count_map[removed_item]
            
            if count_map[item] > m:
                discard_count += 1
                window.pop()
                count_map[item] -= 1
        
        return discard_count

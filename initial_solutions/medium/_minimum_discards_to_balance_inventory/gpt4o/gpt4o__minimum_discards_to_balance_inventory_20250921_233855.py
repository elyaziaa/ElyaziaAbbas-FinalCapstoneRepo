class Solution:
    def minArrivalsToDiscard(self, arrivals, w, m):
        from collections import defaultdict, deque
        
        discard_count = 0
        current_window = defaultdict(int)
        window_queue = deque()
        
        for i, item in enumerate(arrivals):
            window_queue.append(item)
            current_window[item] += 1
            
            if len(window_queue) > w:
                removed_item = window_queue.popleft()
                current_window[removed_item] -= 1
                if current_window[removed_item] == 0:
                    del current_window[removed_item]
            
            if current_window[item] > m:
                discard_count += 1
                current_window[item] -= 1
                window_queue.pop()
        
        return discard_count
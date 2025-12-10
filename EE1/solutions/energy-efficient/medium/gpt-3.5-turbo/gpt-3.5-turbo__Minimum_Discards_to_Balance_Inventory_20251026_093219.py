class Solution:
    def solve(self, arrivals, w, m):
        def count_discards(arrivals, w, m):
            count = 0
            window = {}
            for i in range(len(arrivals)):
                if i >= w:
                    window[arrivals[i - w]] -= 1
                    if window[arrivals[i - w]] == m - 1:
                        count -= 1
                window[arrivals[i]] = window.get(arrivals[i], 0) + 1
                if window[arrivals[i]] == m + 1:
                    count += 1
            return count
        
        return count_discards(arrivals, w, m)
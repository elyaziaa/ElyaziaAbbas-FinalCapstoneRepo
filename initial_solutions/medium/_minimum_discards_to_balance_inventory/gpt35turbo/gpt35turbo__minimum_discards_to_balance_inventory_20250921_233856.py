class Solution:
    def minArrivalsToDiscard(self, arrivals, w: int, m: int):
        n = len(arrivals)
        count = {}
        discard = 0
        
        for i in range(n):
            if i >= w:
                count[arrivals[i - w]] -= 1
                
            if arrivals[i] not in count:
                count[arrivals[i]] = 1
            else:
                count[arrivals[i]] += 1
                
            if count[arrivals[i]] > m:
                discard += 1
        
        return discard
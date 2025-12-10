class Solution:
    def minTravelTime(self, l, n, k, position, time):
        import heapq
        
        # Calculate initial travel time
        travel_time = 0
        segments = []
        for i in range(n - 1):
            distance = position[i + 1] - position[i]
            travel_time += distance * time[i]
            if i > 0:
                heapq.heappush(segments, (time[i] + time[i - 1], i))
        
        # Perform k merges
        for _ in range(k):
            while segments:
                merge_time, i = heapq.heappop(segments)
                if i < len(time) - 1 and time[i] + time[i - 1] == merge_time:
                    break
            else:
                break
            
            # Merge segments i-1 and i
            distance = position[i + 1] - position[i - 1]
            travel_time -= (position[i] - position[i - 1]) * time[i - 1]
            travel_time -= (position[i + 1] - position[i]) * time[i]
            time[i] += time[i - 1]
            travel_time += distance * time[i]
            
            # Remove the merged segment
            del position[i]
            del time[i - 1]
            
            # Update the heap
            if i > 1:
                heapq.heappush(segments, (time[i - 1] + time[i - 2], i - 1))
            if i < len(time) - 1:
                heapq.heappush(segments, (time[i] + time[i + 1], i))
        
        return travel_time
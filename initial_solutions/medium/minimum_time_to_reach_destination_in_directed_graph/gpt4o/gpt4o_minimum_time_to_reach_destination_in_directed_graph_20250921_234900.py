class Solution:
    def minTime(self, n, edges):
        from collections import defaultdict, deque
        import heapq

        graph = defaultdict(list)
        for u, v, start, end in edges:
            graph[u].append((v, start, end))

        pq = [(0, 0)]  # (time, node)
        min_time = {0: 0}

        while pq:
            time, node = heapq.heappop(pq)

            if node == n - 1:
                return time

            if time > min_time.get(node, float('inf')):
                continue

            for neighbor, start, end in graph[node]:
                wait_time = max(0, start - time)
                arrival_time = time + wait_time + 1

                if arrival_time <= end and arrival_time < min_time.get(neighbor, float('inf')):
                    min_time[neighbor] = arrival_time
                    heapq.heappush(pq, (arrival_time, neighbor))

        return -1
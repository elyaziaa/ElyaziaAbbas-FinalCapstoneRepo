class Solution:
    def solve(self, edges, online, k):
        from collections import defaultdict
        import heapq

        n = len(online)
        graph = defaultdict(list)
        
        for u, v, cost in edges:
            if online[v]:
                graph[u].append((v, cost))
        
        def dijkstra():
            pq = [(-float('inf'), 0, 0)]  # (min_edge_cost, total_cost, node)
            best = {}
            while pq:
                min_edge_cost, total_cost, node = heapq.heappop(pq)
                min_edge_cost = -min_edge_cost
                if node in best and best[node] >= min_edge_cost:
                    continue
                best[node] = min_edge_cost
                if node == n - 1:
                    return min_edge_cost
                for neighbor, cost in graph[node]:
                    new_total_cost = total_cost + cost
                    if new_total_cost <= k:
                        new_min_edge_cost = min(min_edge_cost, cost)
                        heapq.heappush(pq, (-new_min_edge_cost, new_total_cost, neighbor))
            return -1
        
        return dijkstra()

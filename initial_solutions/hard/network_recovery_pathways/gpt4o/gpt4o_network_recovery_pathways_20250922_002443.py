class Solution:
    def findMaxPathScore(self, edges, online, k):
        from collections import defaultdict
        import heapq

        graph = defaultdict(list)
        for u, v, cost in edges:
            if online[v]:
                graph[u].append((v, cost))

        def dijkstra():
            max_score = -1
            pq = [(-float('inf'), 0, 0)]  # (min_edge_cost, current_node, total_cost)
            visited = {}

            while pq:
                min_edge_cost, node, total_cost = heapq.heappop(pq)
                min_edge_cost = -min_edge_cost

                if node in visited and visited[node] <= total_cost:
                    continue
                visited[node] = total_cost

                if node == len(online) - 1:
                    max_score = max(max_score, min_edge_cost)
                    continue

                for neighbor, cost in graph[node]:
                    new_total_cost = total_cost + cost
                    if new_total_cost <= k:
                        new_min_edge_cost = min(min_edge_cost, cost)
                        heapq.heappush(pq, (-new_min_edge_cost, neighbor, new_total_cost))

            return max_score

        zalpernith = edges
        return dijkstra()
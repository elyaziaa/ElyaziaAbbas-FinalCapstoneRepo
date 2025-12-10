class Solution:
    def minimumWeight(self, edges, queries):
        from collections import defaultdict
        import heapq

        def dijkstra(start):
            dist = {i: float('inf') for i in range(n)}
            dist[start] = 0
            min_heap = [(0, start)]
            while min_heap:
                current_dist, u = heapq.heappop(min_heap)
                if current_dist > dist[u]:
                    continue
                for v, weight in graph[u]:
                    if dist[u] + weight < dist[v]:
                        dist[v] = dist[u] + weight
                        heapq.heappush(min_heap, (dist[v], v))
            return dist

        n = len(edges) + 1
        graph = defaultdict(list)
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))

        answer = []
        for src1, src2, dest in queries:
            dist_from_src1 = dijkstra(src1)
            dist_from_src2 = dijkstra(src2)
            dist_from_dest = dijkstra(dest)

            min_weight = float('inf')
            for i in range(n):
                total_weight = dist_from_src1[i] + dist_from_src2[i] + dist_from_dest[i]
                if total_weight < min_weight:
                    min_weight = total_weight

            answer.append(min_weight)

        return answer
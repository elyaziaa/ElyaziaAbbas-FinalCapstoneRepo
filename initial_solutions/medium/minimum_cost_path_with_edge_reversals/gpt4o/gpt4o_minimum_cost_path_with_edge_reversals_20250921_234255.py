class Solution:
    def minCost(self, n, edges):
        import heapq
        from collections import defaultdict, deque

        graph = defaultdict(list)
        reverse_graph = defaultdict(list)

        for u, v, w in edges:
            graph[u].append((v, w))
            reverse_graph[v].append((u, w))

        def dijkstra():
            pq = [(0, 0, False)]
            dist = {(0, False): 0}
            while pq:
                cost, node, used_switch = heapq.heappop(pq)
                if node == n - 1:
                    return cost
                if dist.get((node, used_switch), float('inf')) < cost:
                    continue
                for nei, w in graph[node]:
                    new_cost = cost + w
                    if new_cost < dist.get((nei, used_switch), float('inf')):
                        dist[(nei, used_switch)] = new_cost
                        heapq.heappush(pq, (new_cost, nei, used_switch))
                if not used_switch:
                    for nei, w in reverse_graph[node]:
                        new_cost = cost + 2 * w
                        if new_cost < dist.get((nei, True), float('inf')):
                            dist[(nei, True)] = new_cost
                            heapq.heappush(pq, (new_cost, nei, True))
            return -1

        return dijkstra()
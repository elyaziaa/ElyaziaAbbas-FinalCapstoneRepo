class Solution:
    def solve(self, n, nums, maxDiff, queries):
        def build_graph(nums, maxDiff):
            graph = {}
            for i in range(len(nums)):
                for j in range(i+1, len(nums)):
                    if abs(nums[i] - nums[j]) <= maxDiff:
                        if i not in graph:
                            graph[i] = []
                        if j not in graph:
                            graph[j] = []
                        graph[i].append(j)
                        graph[j].append(i)
            return graph
        
        def bfs(graph, start, end):
            queue = [(start, 0)]
            visited = set()
            while queue:
                node, dist = queue.pop(0)
                if node == end:
                    return dist
                visited.add(node)
                for neighbor in graph.get(node, []):
                    if neighbor not in visited:
                        queue.append((neighbor, dist + 1))
            return -1
        
        graph = build_graph(nums, maxDiff)
        answer = []
        for query in queries:
            u, v = query
            if u not in graph or v not in graph:
                answer.append(-1)
            else:
                answer.append(bfs(graph, u, v))
        
        return answer
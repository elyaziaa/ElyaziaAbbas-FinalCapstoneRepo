class Solution:
    def baseUnitConversions(self, conversions):
        from collections import defaultdict, deque
        
        MOD = 10**9 + 7
        n = len(conversions) + 1
        graph = defaultdict(list)
        
        for source, target, factor in conversions:
            graph[source].append((target, factor))
        
        baseUnitConversion = [-1] * n
        baseUnitConversion[0] = 1
        
        queue = deque([0])
        
        while queue:
            current = queue.popleft()
            current_conversion = baseUnitConversion[current]
            
            for neighbor, factor in graph[current]:
                if baseUnitConversion[neighbor] == -1:
                    baseUnitConversion[neighbor] = (current_conversion * factor) % MOD
                    queue.append(neighbor)
        
        return baseUnitConversion
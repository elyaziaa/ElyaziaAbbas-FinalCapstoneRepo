class Solution:
    def baseUnitConversions(self, conversions):
        MOD = 10**9 + 7
        n = len(conversions) + 1
        baseUnitConversion = [0] * n
        baseUnitConversion[0] = 1
        
        graph = {}
        for source, target, factor in conversions:
            if source not in graph:
                graph[source] = []
            graph[source].append((target, factor))
        
        stack = [(0, 1)]
        while stack:
            unit, amount = stack.pop()
            for next_unit, conversion_factor in graph.get(unit, []):
                new_amount = (amount * conversion_factor) % MOD
                baseUnitConversion[next_unit] = new_amount
                stack.append((next_unit, new_amount))
        
        return baseUnitConversion
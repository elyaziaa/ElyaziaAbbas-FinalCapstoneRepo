class Solution:
    def maxBalancedShipments(self, weight):
        n = len(weight)
        max_shipments = 0
        i = 0
        
        while i < n:
            max_weight = weight[i]
            j = i
            while j < n and weight[j] <= max_weight:
                max_weight = max(max_weight, weight[j])
                j += 1
            
            if j < n and weight[j] < max_weight:
                max_shipments += 1
                i = j + 1
            else:
                i += 1
        
        return max_shipments
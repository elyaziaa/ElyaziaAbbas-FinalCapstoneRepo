class Solution:
    def solve(self, weight):
        n = len(weight)
        max_shipments = 0
        
        def is_balanced_shipment(sub_arr):
            max_weight = max(sub_arr)
            return sub_arr[-1] < max_weight
        
        for i in range(1 << n):
            shipments = []
            for j in range(n):
                if i & (1 << j):
                    shipments.append(weight[j])
            if all(is_balanced_shipment(shipments[i:i+2]) for i in range(len(shipments)-1)):
                max_shipments = max(max_shipments, len(shipments))
        
        return max_shipments
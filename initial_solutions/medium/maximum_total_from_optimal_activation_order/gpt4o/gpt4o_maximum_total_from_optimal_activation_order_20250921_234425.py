class Solution:
    def maxTotal(self, value, limit):
        n = len(value)
        elements = sorted(range(n), key=lambda i: (-value[i], limit[i]))
        active_count = 0
        total = 0
        for i in elements:
            if active_count < limit[i]:
                total += value[i]
                active_count += 1
        return total
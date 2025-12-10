class Solution:
    def solve(self, s: str) -> int:
        n = len(s)
        count = s.count('1')
        
        max_count = count
        for i in range(1, n):
            if s[i] == '1':
                count += 1
            else:
                count = 0
            max_count = max(max_count, count)
        
        return max_count

# Example usage
sol = Solution()
print(sol.solve("01"))  # Output: 1
print(sol.solve("0100"))  # Output: 4
print(sol.solve("1000100"))  # Output: 7
print(sol.solve("01010"))  # Output: 4
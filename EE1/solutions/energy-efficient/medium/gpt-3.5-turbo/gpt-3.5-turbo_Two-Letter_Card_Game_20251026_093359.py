class Solution:
    def maxPoints(self, cards, x):
        count = {}
        for card in cards:
            if x in card:
                diff = card.replace(x, '')
                count[diff] = count.get(diff, 0) + 1
        
        ans = 0
        for val in count.values():
            ans += val // 2
        
        return ans * 2

# Example test cases
sol = Solution()
print(sol.maxPoints(["aa","ab","ba","ac"], "a")) # Output: 2
print(sol.maxPoints(["aa","ab","ba"], "a")) # Output: 1
print(sol.maxPoints(["aa","ab","ba","ac"], "b")) # Output: 0
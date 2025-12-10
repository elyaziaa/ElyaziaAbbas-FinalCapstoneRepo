class Solution:
    def solve(self, s, k):
        result = []
        for char in s:
            if char.islower():
                result.append(char)
            elif char == '*':
                if result:
                    result.pop()
            elif char == '#':
                result.extend(result)
            elif char == '%':
                result.reverse()
        
        if k < len(result):
            return result[k]
        else:
            return '.'

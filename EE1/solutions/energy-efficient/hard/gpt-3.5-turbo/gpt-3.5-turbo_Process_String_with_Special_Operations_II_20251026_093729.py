class Solution:
    def solve(self, s, k):
        stack = []
        
        for char in s:
            if char.isalpha():
                stack.append(char)
            elif char == '*':
                if stack:
                    stack.pop()
            elif char == '#':
                stack += stack
            elif char == '%':
                stack = stack[::-1]
        
        if k < len(stack):
            return stack[k]
        else:
            return '.'
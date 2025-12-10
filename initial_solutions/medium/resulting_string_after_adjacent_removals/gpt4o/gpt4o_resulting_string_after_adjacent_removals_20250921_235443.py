class Solution:
    def resultingString(self, s):
        stack = []
        for char in s:
            if stack and (ord(stack[-1]) - ord(char)) % 26 == 1:
                stack.pop()
            else:
                stack.append(char)
        return ''.join(stack)
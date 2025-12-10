class Solution:
    def lexicographicallySmallestString(self, s: str):
        stack = []
        
        for char in s:
            if stack and ord(stack[-1]) == ord(char) - 1:
                stack.pop()
            else:
                stack.append(char)
        
        return ''.join(stack)
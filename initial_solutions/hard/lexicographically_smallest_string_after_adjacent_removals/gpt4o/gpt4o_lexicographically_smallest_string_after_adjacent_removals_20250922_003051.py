class Solution:
    def lexicographicallySmallestString(self, s):
        stack = []
        for char in s:
            while stack and (ord(stack[-1]) + 1) % 26 == ord(char) % 26:
                stack.pop()
            stack.append(char)
        return ''.join(stack)
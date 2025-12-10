class Solution:
    def makeStringGood(self, s: str):
        stack = []
        
        for char in s:
            if stack and abs(ord(stack[-1]) - ord(char)) == 32:
                stack.pop()
            else:
                stack.append(char)
        
        return len(stack)
class Solution:
    def calculateScore(self, instructions, values):
        n = len(instructions)
        score = 0
        i = 0
        visited = set()
        
        while 0 <= i < n and i not in visited:
            visited.add(i)
            if instructions[i] == "add":
                score += values[i]
                i += 1
            elif instructions[i] == "jump":
                i += values[i]
        
        return score
class Solution:
    def calculateScore(self, instructions, values):
        n = len(instructions)
        visited = set()
        score = 0
        i = 0
        
        while i >= 0 and i < n and i not in visited:
            visited.add(i)
            if instructions[i] == "add":
                score += values[i]
                i += 1
            elif instructions[i] == "jump":
                i += values[i]
        
        return score

def main():
    solution = Solution()
    
    easy_instructions = ["add", "add", "jump", "add"]
    easy_values = [1, 2, 2, 3]
    easy_score = solution.calculateScore(easy_instructions, easy_values)
    print(easy_score)  # Expected output: 6

    medium_instructions = ["add", "jump", "add", "add", "jump", "add"]
    medium_values = [1, 2, 3, 4, 2, 5]
    medium_score = solution.calculateScore(medium_instructions, medium_values)
    print(medium_score)  # Expected output: 9

main()
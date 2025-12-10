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
    
    # Easy test case
    instructions_easy = ["add", "add", "jump", "add"]
    values_easy = [1, 2, 2, 3]
    print(solution.calculateScore(instructions_easy, values_easy))  # Expected output: 6
    
    # Medium test case
    instructions_medium = ["add", "jump", "add", "add", "jump"]
    values_medium = [5, 2, 3, 1, 1]
    print(solution.calculateScore(instructions_medium, values_medium))  # Expected output: 9

if __name__ == "__main__":
    main()
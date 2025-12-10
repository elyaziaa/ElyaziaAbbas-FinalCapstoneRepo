class Solution:
    def calculateScore(self, instructions, values):
        n = len(instructions)
        score = 0
        i = 0
        visited = set()
        
        while 0 <= i < n:
            if i in visited:
                break
            visited.add(i)
            
            if instructions[i] == "add":
                score += values[i]
                i += 1
            elif instructions[i] == "jump":
                i += values[i]
        
        return score

def main():
    solution = Solution()
    
    easy_instructions = ["add", "add", "add"]
    easy_values = [1, 2, 3]
    easy_score = solution.calculateScore(easy_instructions, easy_values)
    print(easy_score)  # Expected output: 6
    
    medium_instructions = ["add", "jump", "add", "add"]
    medium_values = [1, 2, 3, 4]
    medium_score = solution.calculateScore(medium_instructions, medium_values)
    print(medium_score)  # Expected output: 5

main()
class Solution:
    def totalNumbers(self, digits):
        from itertools import permutations
        
        unique_numbers = set()
        
        for perm in permutations(digits, 3):
            if perm[0] != 0 and perm[2] % 2 == 0:
                number = perm[0] * 100 + perm[1] * 10 + perm[2]
                unique_numbers.add(number)
        
        return len(unique_numbers)
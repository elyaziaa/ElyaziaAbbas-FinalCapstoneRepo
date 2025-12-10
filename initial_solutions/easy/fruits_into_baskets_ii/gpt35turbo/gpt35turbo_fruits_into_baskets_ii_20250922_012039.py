class Solution:
    def numOfUnplacedFruits(self, fruits, baskets):
        unplaced = 0
        placed = set()
        
        for i in range(len(fruits)):
            for j in range(len(baskets)):
                if fruits[i] <= baskets[j] and j not in placed:
                    placed.add(j)
                    break
            else:
                unplaced += 1
        
        return unplaced
class Solution:
    def numOfUnplacedFruits(self, fruits, baskets):
        unplaced_count = 0
        basket_used = [False] * len(baskets)
        
        for fruit in fruits:
            placed = False
            for i in range(len(baskets)):
                if not basket_used[i] and baskets[i] >= fruit:
                    basket_used[i] = True
                    placed = True
                    break
            if not placed:
                unplaced_count += 1
        
        return unplaced_count
class Solution:
    def max_walls_destroyed(self, robots, distance, walls):
        walls_set = set(walls)
        walls_destroyed = 0
        
        for i in range(len(robots)):
            if distance[i] == 0:
                continue
            
            left = robots[i] - distance[i]
            right = robots[i] + distance[i]
            
            while left <= right:
                if left in walls_set:
                    walls_destroyed += 1
                    walls_set.remove(left)
                    break
                left += 1
        
        return walls_destroyed
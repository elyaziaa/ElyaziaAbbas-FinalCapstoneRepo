class Solution:
    def maxWalls(self, robots, distance, walls):
        robots = sorted(zip(robots, distance))
        walls = sorted(walls)
        
        destroyed_walls = set()
        
        for robot_pos, max_dist in robots:
            left_limit = robot_pos - max_dist
            right_limit = robot_pos + max_dist
            
            # Check left direction
            for wall in walls:
                if wall < robot_pos:
                    if wall >= left_limit:
                        destroyed_walls.add(wall)
                    else:
                        break
                else:
                    break
            
            # Check right direction
            for wall in walls:
                if wall > robot_pos:
                    if wall <= right_limit:
                        destroyed_walls.add(wall)
                    else:
                        break
                else:
                    continue
        
        return len(destroyed_walls)
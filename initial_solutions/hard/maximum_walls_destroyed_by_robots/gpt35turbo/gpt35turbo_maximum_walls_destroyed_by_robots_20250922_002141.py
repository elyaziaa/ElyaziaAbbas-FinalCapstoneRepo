class Solution:
    def maxWalls(self, robots, distance, walls):
        walls.sort()
        robots.sort()
        
        walls_destroyed = 0
        robot_idx = 0
        for robot_pos, robot_dist in zip(robots, distance):
            while robot_idx < len(walls) and walls[robot_idx] <= robot_pos + robot_dist:
                if walls[robot_idx] >= robot_pos - robot_dist:
                    walls_destroyed += 1
                robot_idx += 1
        
        return walls_destroyed
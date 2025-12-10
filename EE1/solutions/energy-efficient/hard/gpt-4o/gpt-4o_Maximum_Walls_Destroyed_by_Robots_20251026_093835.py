class Solution:
    def solve(self, robots, distance, walls):
        robots_with_range = []
        for i in range(len(robots)):
            robots_with_range.append((robots[i] - distance[i], robots[i], robots[i] + distance[i]))

        robots_with_range.sort()
        walls.sort()

        destroyed_walls = set()
        
        for left, robot, right in robots_with_range:
            # Check left direction
            idx = self.find_first_ge(walls, left)
            while idx < len(walls) and walls[idx] <= robot:
                destroyed_walls.add(walls[idx])
                idx += 1

            # Check right direction
            idx = self.find_first_ge(walls, robot)
            while idx < len(walls) and walls[idx] <= right:
                destroyed_walls.add(walls[idx])
                idx += 1

        return len(destroyed_walls)

    def find_first_ge(self, arr, x):
        low, high = 0, len(arr)
        while low < high:
            mid = (low + high) // 2
            if arr[mid] < x:
                low = mid + 1
            else:
                high = mid
        return low

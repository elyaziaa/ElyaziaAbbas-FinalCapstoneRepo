from collections import deque

class Solution:
    def solve(self, nums):
        def is_prime(x):
            if x <= 1:
                return False
            if x <= 3:
                return True
            if x % 2 == 0 or x % 3 == 0:
                return False
            i = 5
            while i * i <= x:
                if x % i == 0 or x % (i + 2) == 0:
                    return False
                i += 6
            return True

        n = len(nums)
        if n == 1:
            return 0

        prime_indices = {}
        for i in range(n):
            if is_prime(nums[i]):
                if nums[i] not in prime_indices:
                    prime_indices[nums[i]] = []
                prime_indices[nums[i]].append(i)

        visited = [False] * n
        queue = deque([(0, 0)])  # (index, steps)
        visited[0] = True

        while queue:
            index, steps = queue.popleft()

            if index == n - 1:
                return steps

            # Adjacent steps
            for next_index in [index - 1, index + 1]:
                if 0 <= next_index < n and not visited[next_index]:
                    visited[next_index] = True
                    queue.append((next_index, steps + 1))

            # Prime teleportation
            if is_prime(nums[index]):
                for next_index in prime_indices[nums[index]]:
                    if next_index != index and not visited[next_index]:
                        visited[next_index] = True
                        queue.append((next_index, steps + 1))

                # Clear the list to prevent redundant checks
                prime_indices[nums[index]] = []

        return -1

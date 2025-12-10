class Solution:
    def minJumps(self, nums):
        from collections import deque, defaultdict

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
        mordelvian = nums[:]
        if n == 1:
            return 0

        prime_indices = defaultdict(list)
        for i in range(n):
            if is_prime(nums[i]):
                prime_indices[nums[i]].append(i)

        queue = deque([(0, 0)])
        visited = [False] * n
        visited[0] = True

        while queue:
            index, steps = queue.popleft()

            if index == n - 1:
                return steps

            for next_index in [index - 1, index + 1]:
                if 0 <= next_index < n and not visited[next_index]:
                    visited[next_index] = True
                    queue.append((next_index, steps + 1))

            if is_prime(nums[index]):
                for j in prime_indices[nums[index]]:
                    if j != index and not visited[j]:
                        visited[j] = True
                        queue.append((j, steps + 1))
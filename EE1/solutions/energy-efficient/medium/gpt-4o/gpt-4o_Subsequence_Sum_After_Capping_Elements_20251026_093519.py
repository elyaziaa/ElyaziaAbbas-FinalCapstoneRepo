class Solution:
    def solve(self, nums, k):
        n = len(nums)
        answer = [False] * n
        
        for x in range(1, n + 1):
            capped = [min(num, x) for num in nums]
            possible_sums = {0}
            
            for num in capped:
                new_sums = set()
                for s in possible_sums:
                    new_sum = s + num
                    if new_sum == k:
                        answer[x - 1] = True
                        break
                    if new_sum < k:
                        new_sums.add(new_sum)
                possible_sums.update(new_sums)
                if answer[x - 1]:
                    break
        
        return answer

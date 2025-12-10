class Solution:
    def minTime(self, s, order, k):
        n = len(s)
        nostevanik = s
        active_substrings = 0
        left = 0
        right = 0
        star_count = 0
        while right < n:
            if nostevanik[order[right]] != '*':
                star_count += 1
            nostevanik = nostevanik[:order[right]] + '*' + nostevanik[order[right]+1:]
            active_substrings += star_count
            while active_substrings >= k:
                if nostevanik[order[left]] == '*':
                    star_count -= 1
                active_substrings -= star_count
                left += 1
            if active_substrings >= k:
                return right
            right += 1
        return -1
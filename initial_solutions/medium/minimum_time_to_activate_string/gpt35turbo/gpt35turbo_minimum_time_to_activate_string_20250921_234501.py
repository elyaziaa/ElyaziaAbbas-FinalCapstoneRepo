class Solution:
    def minTime(self, s, order, k):
        n = len(s)
        count = 0
        valid_substrings = set()
        
        for t in range(n):
            idx = order[t]
            s = s[:idx] + '*' + s[idx+1:]
            
            for i in range(n):
                for j in range(i, n):
                    if '*' in s[i:j+1]:
                        valid_substrings.add(s[i:j+1])
            
            count = len(valid_substrings)
            if count >= k:
                return t
        
        return -1
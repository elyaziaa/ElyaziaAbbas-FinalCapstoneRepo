class Solution:
    def numOfSubsequences(self, s: str):
        def count_subsequences(s):
            count = 0
            for i in range(len(s)):
                if s[i] == 'L':
                    for j in range(i+1, len(s)):
                        if s[j] == 'C':
                            for k in range(j+1, len(s)):
                                if s[k] == 'T':
                                    count += 1
            return count
        
        max_count = count_subsequences(s)
        
        for i in range(len(s)+1):
            new_s = s[:i] + 'L' + s[i:]
            max_count = max(max_count, count_subsequences(new_s))
        
        return max_count
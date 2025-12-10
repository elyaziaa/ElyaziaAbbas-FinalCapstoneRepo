class Solution:
    def countKConstraintSubstrings(self, s, k):
        count = 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                sub = s[i:j+1]
                count_0 = sub.count('0')
                count_1 = sub.count('1')
                if count_0 <= k or count_1 <= k:
                    count += 1
        return count
class Solution:
    def countSubstrings(self, s: str):
        count = 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                if int(s[j]) != 0 and int(s[j]) % int(s[i]) == 0:
                    count += 1
        return count
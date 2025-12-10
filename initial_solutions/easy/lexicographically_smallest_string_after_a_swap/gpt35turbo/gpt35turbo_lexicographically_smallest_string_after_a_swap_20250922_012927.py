class Solution:
    def getSmallestString(self, s: str):
        s = list(s)
        n = len(s)
        
        for i in range(n):
            for j in range(i+1, n):
                if (int(s[i]) % 2 == 0 and int(s[j]) % 2 == 0) or (int(s[i]) % 2 != 0 and int(s[j]) % 2 != 0):
                    s[i], s[j] = s[j], s[i]
                    return "".join(s)
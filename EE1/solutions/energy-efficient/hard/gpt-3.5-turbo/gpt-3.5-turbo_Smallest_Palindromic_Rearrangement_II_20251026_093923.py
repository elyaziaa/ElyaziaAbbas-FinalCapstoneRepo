class Solution:
    def kthSmallestPalindrome(self, s: str, k: int) -> str:
        n = len(s)
        count = [0] * 26
        for char in s:
            count[ord(char) - ord('a')] += 1
        
        mid = ''
        left = ''
        for i in range(26):
            if count[i] % 2 == 1:
                mid = chr(i + ord('a'))
                count[i] -= 1
            count[i] //= 2
            left += chr(i + ord('a')) * count[i]
        
        if k > math.factorial(n // 2):
            return ''
        
        res = ''
        for i in range(n // 2):
            for j in range(26):
                if count[j] == 0:
                    continue
                count[j] -= 1
                cur = left[:i] + chr(j + ord('a')) + left[i:]
                perm = self.permutations(cur)
                if k <= len(perm):
                    res += chr(j + ord('a'))
                    left = cur
                    break
                k -= len(perm)
                count[j] += 1
        
        return res + mid + res[::-1]
    
    def permutations(self, s):
        res = []
        self.dfs(s, '', [False] * len(s), res)
        return res
    
    def dfs(self, s, path, visited, res):
        if len(path) == len(s):
            res.append(path)
            return
        for i in range(len(s)):
            if visited[i] or (i > 0 and s[i] == s[i - 1] and not visited[i - 1]):
                continue
            visited[i] = True
            self.dfs(s, path + s[i], visited, res)
            visited[i] = False
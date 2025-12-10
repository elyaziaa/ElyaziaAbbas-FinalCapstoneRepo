class Solution:
    def minOperations(self, word1: str, word2: str) -> int:
        def minOpsHelper(s1, s2, memo):
            if not s1 and not s2:
                return 0
            if not s1 or not s2:
                return len(s1) + len(s2)
            if (s1, s2) in memo:
                return memo[(s1, s2)]
            
            if s1[0] == s2[0]:
                memo[(s1, s2)] = minOpsHelper(s1[1:], s2[1:], memo)
            else:
                replace = 1 + minOpsHelper(s1[1:], s2[1:], memo)
                swap = 1 + minOpsHelper(s1[1:], s2, memo)
                reverse = 1 + minOpsHelper(s1[1:], s2[::-1], memo)
                memo[(s1, s2)] = min(replace, swap, reverse)
            
            return memo[(s1, s2)]
        
        memo = {}
        return minOpsHelper(word1, word2, memo)
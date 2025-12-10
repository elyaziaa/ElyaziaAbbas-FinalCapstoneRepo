class Solution:
    def longestCommonPrefix(self, words, k: int):
        def common_prefix(w1, w2):
            i = 0
            while i < len(w1) and i < len(w2) and w1[i] == w2[i]:
                i += 1
            return i
        
        answer = []
        for i in range(len(words)):
            temp = words[:i] + words[i+1:]
            if len(temp) < k:
                answer.append(0)
            else:
                max_prefix = 0
                for j in range(len(temp)):
                    for l in range(j+1, len(temp)):
                        max_prefix = max(max_prefix, common_prefix(temp[j], temp[l]))
                answer.append(max_prefix)
        
        return answer
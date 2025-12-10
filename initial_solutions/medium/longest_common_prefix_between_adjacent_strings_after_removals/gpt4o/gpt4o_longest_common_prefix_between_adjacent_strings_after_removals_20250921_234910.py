class Solution:
    def longestCommonPrefix(self, words):
        def common_prefix_length(a, b):
            min_len = min(len(a), len(b))
            for i in range(min_len):
                if a[i] != b[i]:
                    return i
            return min_len
        
        n = len(words)
        if n == 1:
            return [0]
        
        answer = [0] * n
        prefix_lengths = [0] * (n - 1)
        
        for i in range(n - 1):
            prefix_lengths[i] = common_prefix_length(words[i], words[i + 1])
        
        for i in range(n):
            if i == 0:
                answer[i] = prefix_lengths[1] if n > 2 else 0
            elif i == n - 1:
                answer[i] = prefix_lengths[n - 2]
            else:
                answer[i] = max(prefix_lengths[i - 1], prefix_lengths[i + 1])
        
        return answer
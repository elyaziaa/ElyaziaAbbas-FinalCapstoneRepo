class Solution:
    def longestCommonPrefix(self, words, k):
        from collections import defaultdict
        
        def common_prefix_length(s1, s2):
            min_len = min(len(s1), len(s2))
            for i in range(min_len):
                if s1[i] != s2[i]:
                    return i
            return min_len
        
        n = len(words)
        answer = [0] * n
        
        if k > n - 1:
            return answer
        
        prefix_count = defaultdict(int)
        
        for word in words:
            prefix_count[word] += 1
        
        for i in range(n):
            prefix_count[words[i]] -= 1
            if prefix_count[words[i]] == 0:
                del prefix_count[words[i]]
            
            max_prefix = 0
            for word, count in prefix_count.items():
                if count >= k:
                    max_prefix = max(max_prefix, len(word))
                else:
                    sorted_words = sorted(prefix_count.keys())
                    for j in range(len(sorted_words) - k + 1):
                        current_prefix = sorted_words[j]
                        valid = True
                        for l in range(1, k):
                            if common_prefix_length(current_prefix, sorted_words[j + l]) < len(current_prefix):
                                valid = False
                                break
                        if valid:
                            max_prefix = max(max_prefix, len(current_prefix))
            
            answer[i] = max_prefix
            prefix_count[words[i]] += 1
        
        return answer
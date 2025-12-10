class Solution:
    def supersequences(self, words):
        from itertools import permutations
        from collections import Counter
        
        def is_subsequence(small, large):
            it = iter(large)
            return all(c in it for c in small)
        
        def scs_length(w1, w2):
            for i in range(len(w1) + 1):
                if is_subsequence(w1[i:], w2):
                    return len(w1) + len(w2) - len(w1[i:])
            return len(w1) + len(w2)
        
        def generate_scs(w1, w2):
            min_len = scs_length(w1, w2)
            scs_set = set()
            for perm in permutations(w1 + w2):
                candidate = ''.join(perm)
                if len(candidate) == min_len and is_subsequence(w1, candidate) and is_subsequence(w2, candidate):
                    scs_set.add(candidate)
            return scs_set
        
        unique_scs = set()
        for i in range(len(words)):
            for j in range(i + 1, len(words)):
                scs_set = generate_scs(words[i], words[j])
                unique_scs.update(scs_set)
        
        freq_set = set()
        for scs in unique_scs:
            freq = [0] * 26
            for char in scs:
                freq[ord(char) - ord('a')] += 1
            freq_set.add(tuple(freq))
        
        return [list(freq) for freq in freq_set]
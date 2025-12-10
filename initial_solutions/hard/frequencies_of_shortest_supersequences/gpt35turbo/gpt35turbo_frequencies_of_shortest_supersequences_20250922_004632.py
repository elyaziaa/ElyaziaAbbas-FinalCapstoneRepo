class Solution:
    def supersequences(self, words):
        def get_freq(word):
            freq = [0] * 26
            for char in word:
                freq[ord(char) - ord('a')] += 1
            return freq
        
        def is_permutation(word1, word2):
            return sorted(word1) == sorted(word2)
        
        def generate_scs(words, index, current_scs, scs_set):
            if index == len(words):
                scs_set.add("".join(current_scs))
                return
            
            for i in range(len(words[index])):
                current_scs.append(words[index][i])
                generate_scs(words, index + 1, current_scs, scs_set)
                current_scs.pop()
        
        scs_set = set()
        generate_scs(words, 0, [], scs_set)
        
        scs_freqs = []
        for scs in scs_set:
            freq = get_freq(scs)
            if all(not is_permutation(scs, word) for word in words):
                scs_freqs.append(freq)
        
        return scs_freqs
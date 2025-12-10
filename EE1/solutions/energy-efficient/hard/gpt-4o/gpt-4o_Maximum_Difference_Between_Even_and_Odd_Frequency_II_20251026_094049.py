class Solution:
    def solve(self, s, k):
        max_diff = float('-inf')
        n = len(s)
        
        for start in range(n):
            freq = [0] * 5
            odd_freq = []
            even_freq = []
            
            for end in range(start, n):
                char_idx = int(s[end])
                freq[char_idx] += 1
                
                if freq[char_idx] % 2 == 1:
                    if char_idx not in odd_freq:
                        odd_freq.append(char_idx)
                    if char_idx in even_freq:
                        even_freq.remove(char_idx)
                else:
                    if char_idx not in even_freq:
                        even_freq.append(char_idx)
                    if char_idx in odd_freq:
                        odd_freq.remove(char_idx)
                
                if end - start + 1 >= k:
                    for a in odd_freq:
                        for b in even_freq:
                            max_diff = max(max_diff, freq[a] - freq[b])
        
        return max_diff

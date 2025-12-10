class Solution:
    def shortestMatchingSubstring(self, s, p):
        def is_match(sub, p_parts):
            i, j = 0, 0
            while i < len(sub) and j < len(p_parts):
                if sub[i] == p_parts[j]:
                    j += 1
                i += 1
            return j == len(p_parts)

        p_parts = p.split('*')
        if len(p_parts) != 3:
            return -1

        left, middle, right = p_parts
        min_len = float('inf')
        n = len(s)

        for i in range(n + 1):
            for j in range(i, n + 1):
                sub = s[i:j]
                if is_match(sub, left) and is_match(sub[::-1], right[::-1]) and middle in sub:
                    min_len = min(min_len, len(sub))

        return min_len if min_len != float('inf') else -1
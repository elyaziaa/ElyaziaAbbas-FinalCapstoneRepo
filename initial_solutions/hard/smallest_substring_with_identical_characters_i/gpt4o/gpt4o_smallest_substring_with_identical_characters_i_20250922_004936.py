class Solution:
    def minLength(self, s, numOps):
        def max_identical_length(s, k, char):
            left = 0
            max_len = 0
            count = 0
            for right in range(len(s)):
                if s[right] != char:
                    count += 1
                while count > k:
                    if s[left] != char:
                        count -= 1
                    left += 1
                max_len = max(max_len, right - left + 1)
            return max_len
        
        max_0s = max_identical_length(s, numOps, '0')
        max_1s = max_identical_length(s, numOps, '1')
        
        return min(max_0s, max_1s)
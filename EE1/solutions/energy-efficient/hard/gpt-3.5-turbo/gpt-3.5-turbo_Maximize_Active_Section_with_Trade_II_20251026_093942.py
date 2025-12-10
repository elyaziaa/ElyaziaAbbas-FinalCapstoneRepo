class Solution:
    def solve(self, s, queries):
        def count_active_sections(s):
            count = 0
            max_count = 0
            for char in s:
                if char == '1':
                    count += 1
                    max_count = max(max_count, count)
                else:
                    count = 0
            return max_count
        
        results = []
        for query in queries:
            l, r = query
            substring = s[l:r+1]
            augmented_substring = '1' + substring + '1'
            results.append(count_active_sections(augmented_substring))
        
        return results
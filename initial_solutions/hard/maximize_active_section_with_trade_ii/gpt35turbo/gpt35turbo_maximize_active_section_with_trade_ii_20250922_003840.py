class Solution:
    def maxActiveSectionsAfterTrade(self, s, queries):
        def max_active_sections(s):
            count = 0
            max_count = 0
            for char in s:
                if char == '1':
                    count += 1
                    max_count = max(max_count, count)
                else:
                    count = 0
            return max_count
        
        result = []
        for query in queries:
            substring = '1' + s[query[0]:query[1]+1] + '1'
            result.append(max_active_sections(substring))
        
        return result
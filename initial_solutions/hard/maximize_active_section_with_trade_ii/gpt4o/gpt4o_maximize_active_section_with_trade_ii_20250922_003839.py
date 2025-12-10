class Solution:
    def maxActiveSectionsAfterTrade(self, s, queries):
        def max_active_sections(t):
            max_ones = 0
            current_ones = 0
            for char in t:
                if char == '1':
                    current_ones += 1
                else:
                    max_ones = max(max_ones, current_ones)
                    current_ones = 0
            max_ones = max(max_ones, current_ones)
            return max_ones

        def count_active_sections(t):
            count = 0
            in_active = False
            for char in t:
                if char == '1':
                    if not in_active:
                        count += 1
                        in_active = True
                else:
                    in_active = False
            return count

        answer = []
        for l, r in queries:
            substring = s[l:r+1]
            augmented = '1' + substring + '1'
            max_ones = max_active_sections(augmented)
            active_sections = count_active_sections(augmented)
            answer.append(max(active_sections, max_ones))
        return answer
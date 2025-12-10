class Solution:
    def possibleStringCount(self, word):
        count = 1
        i = 0
        while i < len(word):
            j = i
            while j < len(word) and word[j] == word[i]:
                j += 1
            count *= (j - i)
            i = j
        return count
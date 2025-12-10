class Solution:
    def minDeletion(self, s, k):
        from collections import Counter
        freq = Counter(s)
        if len(freq) <= k:
            return 0
        freq_values = sorted(freq.values(), reverse=True)
        deletions = 0
        while len(freq_values) > k:
            deletions += freq_values.pop()
        return deletions

def main():
    solution = Solution()
    easy_case = solution.minDeletion("aabbcc", 2)
    medium_case = solution.minDeletion("aaabbbccc", 2)
    print(easy_case)
    print(medium_case)

main()
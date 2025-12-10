class Solution:
    def minDeletion(self, s, k):
        freq = {}
        for char in s:
            if char in freq:
                freq[char] += 1
            else:
                freq[char] = 1
        if len(freq) <= k:
            return 0
        freq_values = sorted(freq.values())
        deletions = 0
        while len(freq_values) > k:
            deletions += freq_values.pop(0)
        return deletions

def main():
    solution = Solution()
    easy_case = solution.minDeletion("aabbcc", 2)
    medium_case = solution.minDeletion("aaabbbccc", 2)
    print(easy_case)
    print(medium_case)

main()
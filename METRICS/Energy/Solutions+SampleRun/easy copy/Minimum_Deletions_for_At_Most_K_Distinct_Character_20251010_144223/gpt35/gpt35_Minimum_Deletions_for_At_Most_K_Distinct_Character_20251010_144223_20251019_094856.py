class Solution:
    def minDeletion(self, s, k):
        freq = {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1
        
        distinct_chars = len(freq)
        if distinct_chars <= k:
            return 0
        else:
            sorted_freq = sorted(freq.values())
            deletions = sum(sorted_freq[:distinct_chars - k])
            return deletions

def main():
    solution = Solution()
    easy_case = solution.minDeletion("aabbcc", 2)
    medium_case = solution.minDeletion("aaabbbccc", 2)
    print(easy_case)
    print(medium_case)

main()
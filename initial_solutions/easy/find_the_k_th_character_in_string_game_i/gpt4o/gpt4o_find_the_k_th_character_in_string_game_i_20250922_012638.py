class Solution:
    def kthCharacter(self, k):
        word = "a"
        while len(word) < k:
            new_word = ''.join(chr(ord(c) + 1) for c in word)
            word += new_word
        return word[k - 1]
class Solution:
    def kthCharacter(self, k: int):
        word = "a"
        while len(word) < k:
            new_word = ""
            for char in word:
                new_word += chr((ord(char) - ord('a') + 1) % 26 + ord('a'))
            word += new_word
        return word[k-1]
class Solution:
    def maxFreqSum(self, s: str):
        vowels = ['a', 'e', 'i', 'o', 'u']
        vowel_freq = {vowel: s.count(vowel) for vowel in vowels}
        consonant_freq = {char: s.count(char) for char in set(s) if char not in vowels}
        
        max_vowel_freq = max(vowel_freq.values()) if vowel_freq else 0
        max_consonant_freq = max(consonant_freq.values()) if consonant_freq else 0
        
        return max_vowel_freq + max_consonant_freq
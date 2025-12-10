class Solution:
    def maxFreqSum(self, s: str):
        vowels = 'aeiou'
        vowel_count = {}
        consonant_count = {}
        
        for char in s:
            if char in vowels:
                if char in vowel_count:
                    vowel_count[char] += 1
                else:
                    vowel_count[char] = 1
            else:
                if char in consonant_count:
                    consonant_count[char] += 1
                else:
                    consonant_count[char] = 1
        
        max_vowel_freq = max(vowel_count.values(), default=0)
        max_consonant_freq = max(consonant_count.values(), default=0)
        
        return max_vowel_freq + max_consonant_freq
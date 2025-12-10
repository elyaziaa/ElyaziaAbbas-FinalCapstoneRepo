class Solution:
    def smallestPalindrome(self, s: str):
        char_count = [0] * 26
        for char in s:
            char_count[ord(char) - ord('a')] += 1
        
        result = []
        odd_char = ''
        
        for i in range(26):
            if char_count[i] % 2 == 1:
                if odd_char:
                    return ""
                odd_char = chr(i + ord('a'))
            result.extend([chr(i + ord('a'))] * (char_count[i] // 2))
        
        result.sort()
        result_str = ''.join(result)
        return result_str + odd_char + result_str[::-1]
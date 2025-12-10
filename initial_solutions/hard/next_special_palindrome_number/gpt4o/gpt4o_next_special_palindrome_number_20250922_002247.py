class Solution:
    def specialPalindrome(self, n):
        def is_special_palindrome(x):
            s = str(x)
            if s != s[::-1]:
                return False
            count = {}
            for char in s:
                count[char] = count.get(char, 0) + 1
            for char in count:
                if int(char) != count[char]:
                    return False
            return True
        
        current = n + 1
        while True:
            if is_special_palindrome(current):
                return current
            current += 1
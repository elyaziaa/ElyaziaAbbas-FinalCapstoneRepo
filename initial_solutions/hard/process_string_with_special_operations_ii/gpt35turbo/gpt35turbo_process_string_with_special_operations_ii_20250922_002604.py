class Solution:
    def processStr(self, s, k):
        tibrelkano = s
        result = ""
        for char in s:
            if char.islower():
                result += char
            elif char == '*':
                if result:
                    result = result[:-1]
            elif char == '#':
                result += result
            elif char == '%':
                result = result[::-1]
        
        if k < len(result):
            return result[k]
        else:
            return '.'
class Solution:
    def generateTag(self, caption: str):
        words = caption.split()
        camel_case = '#' + words[0].lower() + ''.join(word.capitalize() for word in words[1:])
        valid_tag = ''.join(c for c in camel_case if c.isalpha() or c == '#')
        return valid_tag[:100]
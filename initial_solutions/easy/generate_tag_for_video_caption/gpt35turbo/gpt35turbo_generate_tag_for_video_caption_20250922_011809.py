class Solution:
    def generateTag(self, caption: str):
        tag = '#' + ''.join([word.capitalize() if i != 0 else word for i, word in enumerate(caption.split())])
        tag = ''.join(filter(str.isalpha, tag))
        return tag[:100]
class Solution:
    def maxHeightOfTriangle(self, red, blue):
        height = 0
        while red > height and blue > height:
            height += 1
            red -= height
            blue -= height
        return height - 1
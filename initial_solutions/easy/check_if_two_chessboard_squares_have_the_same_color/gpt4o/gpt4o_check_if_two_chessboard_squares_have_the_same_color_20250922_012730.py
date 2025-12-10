class Solution:
    def checkTwoChessboards(self, coordinate1, coordinate2):
        def is_black(coordinate):
            column, row = coordinate
            column_index = ord(column) - ord('a')
            row_index = int(row) - 1
            return (column_index + row_index) % 2 == 1
        
        return is_black(coordinate1) == is_black(coordinate2)
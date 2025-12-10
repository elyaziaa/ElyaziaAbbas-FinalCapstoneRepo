class Solution:
    def concatHex36(self, n: int):
        hex_n2 = hex(n * n)[2:].upper()
        hex_n3 = ""
        while n > 0:
            n, remainder = divmod(n, 36)
            if remainder < 10:
                hex_n3 = str(remainder) + hex_n3
            else:
                hex_n3 = chr(55 + remainder) + hex_n3
        return hex_n2 + hex_n3
class Solution:
    def concatHex36(self, n):
        def to_base(num, base):
            chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            if num == 0:
                return "0"
            result = []
            while num > 0:
                result.append(chars[num % base])
                num //= base
            return ''.join(reversed(result))
        
        hex_part = to_base(n**2, 16)
        hex36_part = to_base(n**3, 36)
        return hex_part + hex36_part
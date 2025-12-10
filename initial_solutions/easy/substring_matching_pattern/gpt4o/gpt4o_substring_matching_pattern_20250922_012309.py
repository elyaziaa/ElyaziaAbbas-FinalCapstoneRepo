class Solution:
    def hasMatch(self, s, p):
        star_index = p.index('*')
        prefix = p[:star_index]
        suffix = p[star_index+1:]
        
        if len(prefix) + len(suffix) > len(s):
            return False
        
        for i in range(len(s) - len(prefix) - len(suffix) + 1):
            if s[i:i+len(prefix)] == prefix and s[i+len(prefix)+len(suffix):i+len(prefix)+len(suffix)+len(suffix)] == suffix:
                return True
        
        return False
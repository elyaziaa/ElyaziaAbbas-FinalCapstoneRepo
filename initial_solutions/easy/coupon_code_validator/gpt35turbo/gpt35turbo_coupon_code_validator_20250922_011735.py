class Solution:
    def validateCoupons(self, code, businessLine, isActive):
        valid_coupons = []
        
        for c, b, a in zip(code, businessLine, isActive):
            if a and c.isalnum() and '_' not in c and b in ["electronics", "grocery", "pharmacy", "restaurant"]:
                valid_coupons.append(c)
        
        valid_coupons.sort(key=lambda x: ({"electronics": 0, "grocery": 1, "pharmacy": 2, "restaurant": 3}[businessLine[code.index(x)]], x))
        
        return valid_coupons
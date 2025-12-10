class Solution:
    def validateCoupons(self, code, businessLine, isActive):
        valid_business_lines = ["electronics", "grocery", "pharmacy", "restaurant"]
        valid_coupons = []
        
        for i in range(len(code)):
            if isActive[i] and businessLine[i] in valid_business_lines:
                if code[i] and all(c.isalnum() or c == '_' for c in code[i]):
                    valid_coupons.append((businessLine[i], code[i]))
        
        valid_coupons.sort(key=lambda x: (valid_business_lines.index(x[0]), x[1]))
        
        return [coupon[1] for coupon in valid_coupons]
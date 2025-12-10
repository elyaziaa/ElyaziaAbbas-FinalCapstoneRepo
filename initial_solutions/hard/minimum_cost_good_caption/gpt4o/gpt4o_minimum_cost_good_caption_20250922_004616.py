class Solution:
    def minCostGoodCaption(self, caption):
        n = len(caption)
        if n < 3:
            return ""
        
        result = []
        i = 0
        
        while i < n:
            j = i
            while j < n and caption[j] == caption[i]:
                j += 1
            
            count = j - i
            if count >= 3:
                result.append(caption[i] * count)
            else:
                if i > 0 and caption[i-1] == caption[i]:
                    result.append(caption[i] * 3)
                elif j < n and caption[j] == caption[i]:
                    result.append(caption[i] * 3)
                else:
                    if i > 0 and caption[i-1] < caption[i]:
                        result.append(caption[i-1] * 3)
                    elif j < n and caption[j] > caption[i]:
                        result.append(caption[j] * 3)
                    else:
                        return ""
            
            i = j
        
        return "".join(result)
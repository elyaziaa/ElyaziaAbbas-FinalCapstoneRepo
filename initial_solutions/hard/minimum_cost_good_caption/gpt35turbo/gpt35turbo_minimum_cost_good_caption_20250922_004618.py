class Solution:
    def minCostGoodCaption(self, caption: str):
        def get_next_char(char):
            return chr(ord(char) + 1) if char != 'z' else char
        
        def get_prev_char(char):
            return chr(ord(char) - 1) if char != 'a' else char
        
        def make_good(caption):
            n = len(caption)
            result = list(caption)
            for i in range(n):
                count = 1
                j = i + 1
                while j < n and caption[j] == caption[i]:
                    count += 1
                    j += 1
                if count < 3:
                    if count == 1:
                        result[i] = get_next_char(caption[i])
                    else:
                        result[i] = get_prev_char(caption[i])
                    if i + count < n:
                        result[i + count] = get_next_char(result[i])
                    if i + count + 1 < n:
                        result[i + count + 1] = get_next_char(result[i])
            return "".join(result)
        
        good_caption = make_good(caption)
        return good_caption if good_caption == make_good(good_caption) else ""
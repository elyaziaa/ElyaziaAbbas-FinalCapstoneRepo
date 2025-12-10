class Solution:
    def score(self, cards, x: str):
        count = 0
        while True:
            found_pair = False
            for i in range(len(cards)):
                for j in range(i+1, len(cards)):
                    if x in cards[i] and x in cards[j] and sum(a != b for a, b in zip(cards[i], cards[j])) == 1:
                        count += 1
                        cards.pop(j)
                        cards.pop(i)
                        found_pair = True
                        break
                if found_pair:
                    break
            if not found_pair:
                break
        return count
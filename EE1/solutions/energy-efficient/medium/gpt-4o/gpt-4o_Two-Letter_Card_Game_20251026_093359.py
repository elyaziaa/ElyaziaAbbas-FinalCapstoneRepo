class Solution:
    def solve(self, cards, x):
        from collections import defaultdict
        
        # Filter cards that contain the letter x
        filtered_cards = [card for card in cards if x in card]
        
        # Dictionary to count occurrences of each card
        card_count = defaultdict(int)
        
        # Populate the card_count dictionary
        for card in filtered_cards:
            card_count[card] += 1
        
        points = 0
        
        # Check for compatible pairs
        for card in list(card_count.keys()):
            if card_count[card] > 0:
                # Generate all possible cards that differ by one character
                for i in range(2):
                    for c in 'abcdefghij':
                        if c != card[i]:
                            new_card = card[:i] + c + card[i+1:]
                            if new_card in card_count and card_count[new_card] > 0:
                                # Found a compatible pair
                                points += 1
                                card_count[card] -= 1
                                card_count[new_card] -= 1
                                break
                    if card_count[card] == 0:
                        break
        
        return points

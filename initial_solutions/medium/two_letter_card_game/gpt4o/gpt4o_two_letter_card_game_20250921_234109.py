class Solution:
    def score(self, cards, x):
        from collections import defaultdict
        
        # Filter cards that contain the letter x
        filtered_cards = [card for card in cards if x in card]
        
        # Create a dictionary to store cards by their first character
        first_char_dict = defaultdict(list)
        
        # Populate the dictionary
        for card in filtered_cards:
            first_char_dict[card[0]].append(card)
        
        points = 0
        
        # Check for compatible pairs
        for key, card_list in first_char_dict.items():
            # Create a dictionary to count occurrences of second characters
            second_char_count = defaultdict(int)
            for card in card_list:
                second_char_count[card[1]] += 1
            
            # Calculate pairs
            for count in second_char_count.values():
                points += count // 2
        
        return points
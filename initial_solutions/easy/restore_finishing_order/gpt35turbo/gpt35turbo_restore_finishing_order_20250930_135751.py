class Solution:
    def recoverOrder(self, order, friends):
        friend_dict = {friend: i for i, friend in enumerate(friends)}
        sorted_friends = sorted(friends, key=lambda x: friend_dict[x])
        return sorted_friends
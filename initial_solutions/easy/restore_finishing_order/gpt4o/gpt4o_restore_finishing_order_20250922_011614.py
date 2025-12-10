class Solution:
    def recoverOrder(self, order, friends):
        friends_set = set(friends)
        return [participant for participant in order if participant in friends_set]
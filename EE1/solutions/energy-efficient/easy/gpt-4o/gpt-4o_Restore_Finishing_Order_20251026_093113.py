class Solution:
    def restoreFinishingOrder(self, order, friends):
        friend_set = set(friends)
        return [participant for participant in order if participant in friend_set]

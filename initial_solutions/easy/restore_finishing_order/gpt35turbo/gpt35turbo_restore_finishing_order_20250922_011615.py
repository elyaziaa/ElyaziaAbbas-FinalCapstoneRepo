class Solution:
    def recoverOrder(self, order, friends):
        result = []
        for friend in friends:
            result.append(order.index(friend) + 1)
        return result
class Solution:
    def restoreFinishingOrder(self, order, friends):
        order_dict = {order[i]: i for i in range(len(order))}
        friends_order = sorted(friends, key=lambda x: order_dict[x])
        return friends_order
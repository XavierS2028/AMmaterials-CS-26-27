# OrderList.py

from Order import Order

class OrderList:
    def __init__(self):
        self.orders = list[Order]

    def appendOrder(self, newOrder: Order):
        pass

    def editOrder(self, orderID: int):
        pass

    # Order ID is an index starting at 1
    def removeOrder(self, orderID: int):
        if orderID <= len(self.orders):
            self.orders.pop(orderID - 1)
        else:
            print("Error: OrderID is out of range of orders")
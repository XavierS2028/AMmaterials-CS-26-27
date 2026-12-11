# OrderList.py

from Order import Order
from Sentry import Sentry

class OrderList:
    def __init__(self):
        self.orders = []

    # Adds and starts a new order
    def appendOrder(self):
        newOrder = Order(True)
        self.orders.append(newOrder)

    # Prints out all orders contained within
    def printOrders(self):
        if not len(self.orders) == 0:
            subtotal = 0

            for order in range(len(self.orders)):
                print(f"Order{order + 1}")
                self.orders[order].printOrder()
                subtotal += self.orders[order].getSubtotal()

            print(f"\nTax Amount: ${subtotal * 0.07:.2f}")
            print(f"Final Amount: ${subtotal * 1.07:.2f}")

    # Gets the summed subtotal of every order
    def getSubtotal(self) -> float:
        subtotal = 0

        for order in self.orders:
            subtotal += order.getSubtotal()

        return subtotal
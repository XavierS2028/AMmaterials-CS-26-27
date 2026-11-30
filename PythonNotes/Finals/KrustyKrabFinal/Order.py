# Order.py

# TODO: Make sure all sandwiches are in the list
sandwiches = ["KrabbyPatty", "DoubleKrabbyPatty", "TripleKrabbyPatty", "Footlong"]
coralBits  = ["SmallCoralBits", "MediumCoralBits", "LargeCoralBits"]

class Order:
    def __init__(self):
        # All of the items in this order
        # Formatted as <itemName>, <price>
        self.items = dict[str, float]

        # The subtotal NOT INCLUDING TAXES!!!
        # NOT INCLUDING DISCOUNT
        self.subtotal = 0.0

        # Does this order get a discount?
        # If so, make sure to apply a 10% discount on checkout
        self.hasDiscount = False

    def addItem(self, itemName: str):
        return
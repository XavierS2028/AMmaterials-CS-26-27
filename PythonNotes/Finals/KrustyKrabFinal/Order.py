# Order.py

from Sentry import Sentry
from Menu import Menu

class Order:
    def __init__(self):
        # All of the items in this order
        # Formatted as <itemName>, <price>
        self.items = list[str]

        # The subtotal NOT INCLUDING TAXES!!!
        # NOT INCLUDING DISCOUNT
        self.subtotal = 0.0

        # Does this order get a discount?
        # If so, make sure to apply a 10% discount on checkout
        self.hasDiscount = False

    def addItem(self):
        userInput = Sentry.getValidUserInput(Menu.topLevelMenuText, Menu.topLevelMenuItems)

        if userInput == "KP" or userInput == "Krabby Patty":
            userInput = Sentry.getValidUserInput(Menu.krabbyPattyMenuText, Menu.krabbyPattyMenuItems)

            if userInput == Menu.krabbyPattyMenuItems[0] or userInput == Menu.krabbyPattyMenuItems[3]:
                self.items.append(Menu.krabbyPattyMenuItems[3])
                self.subtotal += Menu.menuItems[Menu.krabbyPattyMenuItems[3]]
            elif userInput == Menu.krabbyPattyMenuItems[1] or userInput == Menu.krabbyPattyMenuItems[4]:
                self.items.append(Menu.krabbyPattyMenuItems[3])
            else:
                self.items.append(Menu.krabbyPattyMenuItems[5])

        if userInput == "CB" or userInput == "Coral Bits":
            userInput = Sentry.getValidUserInput(Menu.coralBitsMenuText, Menu.coralBitsMenuItems)

            if userInput == Menu.coralBitsMenuItems[0] or userInput == Menu.coralBitsMenuItems[3]:
                self.items.append(Menu.coralBitsMenuItems[3])
            elif userInput == Menu.coralBitsMenuItems[1] or userInput == Menu.coralBitsMenuItems[4]:
                self.items.append(Menu.coralBitsMenuItems[3])
            else:
                self.items.append(Menu.krabbyPattyMenuItems[5])

        if userInput == "KM" or userInput == "Krabby Meal":
            pass
        if userInput == "SSD" or userInput == "Salty Sea Dog":
            pass
        if userInput == "FL" or userInput == "Footlong":
            pass
        if userInput == "SSS" or userInput == "Sailor's Surprise":
            pass
        if userInput == "GL" or userInput == "Golden Loaf":
            pass
        if userInput == "KR" or userInput == "Kelp Rings":
            pass
        if userInput == "SS" or userInput == "Seafoam Soda":
            # userInput = Sentry.getValidUserInput(Menu.seafoamSodaMenuText)
            pass
        if userInput == "KS" or userInput == "Kelp Shake":
            pass
        else:
            pass

    def removeItem(self):
        pass
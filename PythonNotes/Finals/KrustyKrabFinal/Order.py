# Order.py

from Sentry import Sentry
from Menu import Menu

class Order:
    def addItem(self):
        pass

    def __init__(self, fillOrder=False):
        # All of the items in this order
        # Formatted as <itemName>, <price>
        self.items = list[str]

        # The subtotal NOT INCLUDING TAXES!!!
        # NOT INCLUDING DISCOUNT
        self.subtotal = 0.0

        # Does this order get a discount?
        # If so, make sure to apply a 10% discount on checkout
        self.hasDiscount = False

        if fillOrder:
            isDone = Sentry.getValidUserInput("Are you done with your order? ", ["Y", "N", "Yes", "No"])

            while not(isDone == "Y" or isDone == "Yes"):
                self.addItem()
                isDone = Sentry.getValidUserInput("Are you done with your order? ", ["Y", "N", "Yes", "No"])



    def addItem(self):
        userInput = Sentry.getValidUserInput(Menu.topLevelMenuText, Menu.topLevelMenuItems)

        if userInput == "KP" or userInput == "Krabby Patty":
            userInput = Sentry.getValidUserInput(Menu.krabbyPattyMenuText, Menu.krabbyPattyMenuItems)

            if userInput == Menu.krabbyPattyMenuItems[0] or userInput == Menu.krabbyPattyMenuItems[3]:
                self.items.append(Menu.krabbyPattyMenuItems[3])
                self.subtotal += Menu.menuItems[Menu.krabbyPattyMenuItems[3]]

            elif userInput == Menu.krabbyPattyMenuItems[1] or userInput == Menu.krabbyPattyMenuItems[4]:
                self.items.append(Menu.krabbyPattyMenuItems[4])
                self.subtotal += Menu.menuItems[Menu.krabbyPattyMenuItems[4]]

            else:
                self.items.append(Menu.krabbyPattyMenuItems[5])
                self.subtotal += Menu.menuItems[Menu.krabbyPattyMenuItems[5]]

        if userInput == "CB" or userInput == "Coral Bits":
            userInput = Sentry.getValidUserInput(Menu.coralBitsMenuText, Menu.coralBitsMenuItems)

            if userInput == Menu.coralBitsMenuItems[0] or userInput == Menu.coralBitsMenuItems[3]:
                self.items.append(Menu.coralBitsMenuItems[3])
                self.subtotal += Menu.menuItems[Menu.coralBitsMenuItems[3]]

            elif userInput == Menu.coralBitsMenuItems[1] or userInput == Menu.coralBitsMenuItems[4]:
                self.items.append(Menu.coralBitsMenuItems[4])
                self.subtotal += Menu.menuItems[Menu.coralBitsMenuItems[4]]
            else:
                self.items.append(Menu.coralBitsMenuItems[5])
                self.subtotal += Menu.menuItems[Menu.coralBitsMenuItems[5]]

        if userInput == "KM" or userInput == "Krabby Meal":
            userInput = Sentry.getValidUserInput(Menu.krabbyMealMenuText, Menu.krabbyMealMenuItems)

            if userInput == Menu.krabbyMealMenuItems[0] or userInput == Menu.krabbyMealMenuItems[3]:
                self.items.append(Menu.krabbyMealMenuItems[3])
                self.subtotal += Menu.menuItems[Menu.krabbyMealMenuItems[3]]

            elif userInput == Menu.krabbyMealMenuItems[1] or userInput == Menu.krabbyMealMenuItems[4]:
                self.items.append(Menu.krabbyMealMenuItems[4])
                self.subtotal += Menu.menuItems[Menu.krabbyMealMenuItems[4]]

            else:
                self.items.append(Menu.krabbyMealMenuItems[5])
                self.subtotal += Menu.menuItems[Menu.krabbyMealMenuItems[5]]

        if userInput == "SSD" or userInput == "Salty Sea Dog":
            self.items.append("Salty Sea Dog")
            self.subtotal += Menu.menuItems["Salty Sea Dog"]

        if userInput == "FL" or userInput == "Footlong":
            self.items.append("Footlong")
            self.subtotal += Menu.menuItems["Footlong"]

        if userInput == "SSS" or userInput == "Sailor's Surprise":
            self.items.append("Sailor's Surprise")
            self.subtotal += Menu.menuItems["Sailor's Surprise"]
            
        if userInput == "GL" or userInput == "Golden Loaf":
            userInput = Sentry.getValidUserInput(Menu.sauceMenuText, ["Y", "N", "Yes", "No"])

            if userInput == "Y" or userInput == "Yes":
                self.items.append("Golden Loaf w/ Sauce")
                self.subtotal += Menu.menuItems["Golden Loaf w/ Sauce"]

            elif userInput == "N" or userInput == "No":
                self.items.append("Golden Loaf")
                self.subtotal += Menu.menuItems["Golden Loaf"]

        if userInput == "KR" or userInput == "Kelp Rings":
            userInput = Sentry.getValidUserInput(Menu.saltySauceMenuText, ["Y", "N", "Yes", "No"])

            if userInput == "Y" or userInput == "Yes":
                self.items.append("Kelp Rings w/ Salty Sauce")
                self.subtotal += Menu.menuItems["Kelp Rings w/ Salty Sauce"]

            elif userInput == "N" or userInput == "No":
                self.items.append("Kelp Rings")
                self.subtotal += Menu.menuItems["Kelp Rings"]

        if userInput == "SS" or userInput == "Seafoam Soda":
            userInput= Sentry.getValidUserInput(Menu.seafoamSodaMenuText, Menu.seafoamSodaMenuItems)

            if userInput == Menu.seafoamSodaMenuItems[0] or userInput == Menu.seafoamSodaMenuItems[3]:
                self.items.append(Menu.seafoamSodaMenuItems[3])
                self.subtotal += Menu.menuItems[Menu.seafoamSodaMenuItems[3]]

            elif userInput == Menu.seafoamSodaMenuItems[1] or userInput == Menu.seafoamSodaMenuItems[4]:
                self.items.append(Menu.seafoamSodaMenuItems[4])
                self.subtotal += Menu.menuItems[Menu.seafoamSodaMenuItems[4]]
            else:
                self.items.append(Menu.seafoamSodaMenuItems[5])
                self.subtotal += Menu.menuItems[Menu.seafoamSodaMenuItems[5]]
            
        if userInput == "KS" or userInput == "Kelp Shake":
            self.items.append("Kelp Shake")
            self.subtotal += Menu.menuItems["Kelp Shake"]

        else:
            print(f"Error: Unhandled menu item '{userInput}'")

    # Prints the order
    def printOrder(self):
        print("Items:")
        for item in self.items:
            print(f"\t{item}")
        print()

    def removeItem(self):
        self.printOrder()

        userInput = Sentry.getValidUserInput("What item do you want to remove? ", self.items)

        self.items.remove(userInput)
        self.subtotal -= Menu.menuItems[userInput]

    def getItems(self) -> list[str]:
        return self.items
    
    def getSubtotal(self) -> float:
        return self.subtotal
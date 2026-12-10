# Order.py

from Sentry import Sentry
from Menu import Menu

class Order:
    # I need a forward declaration here because I want the __init__ function at the top of the class
    def addItem(self):
        pass

    # If fillOrder == True, then it immediately wants to add an item until the user is done
    def __init__(self, fillOrder=False):
        # All of the items in this order
        # Formatted as <itemName>, <price>
        self.items = []

        # The subtotal NOT INCLUDING TAXES!!!
        # NOT INCLUDING DISCOUNT
        self.subtotal = 0.0

        # Does this order get a discount?
        # If so, make sure to apply a 10% discount on checkout
        self.discount = False

        if fillOrder:
            isDone = "No"

            while not(isDone == "Y" or isDone == "Yes"):
                self.addItem()
                self.printOrder()
                isDone = Sentry.getValidUserInput("Are you done with this order? (Yes / No) ", ["Y", "N", "Yes", "No"])

    # Checks if the order needs a discount applied
    def hasDiscount(self):
        hasSandwich = False
        hasCoralBits = False
        hasSoda = False

        # Check for sandwich
        if not len([item for item in self.items if "Patty" in item]) == 0:
            hasSandwich = True
        elif not len([item for item in self.items if "Footlong" in item]) == 0:
            hasSandwich = True

        # Check for Coral Bits
        if not len([item for item in self.items if "Coral Bits" in item]) == 0:
            hasCoralBits = True

        # Check for soda
        if not len([item for item in self.items if "Seafoam Soda" in item]) == 0:
            hasSoda = True

        return ((hasSandwich and hasCoralBits) and hasSoda)        

    # Adds a single item to the order
    def addItem(self):
        userInput = Sentry.getValidUserInput(Menu.topLevelMenuText, Menu.topLevelMenuItems)

        if userInput == "Kp" or userInput == "Krabby Patty":
            subMenuItem = Sentry.getValidUserInput(Menu.krabbyPattyMenuText, Menu.krabbyPattyMenuItems)

            if subMenuItem == Menu.krabbyPattyMenuItems[0] or subMenuItem == Menu.krabbyPattyMenuItems[3]:
                self.items.append(Menu.krabbyPattyMenuItems[3])
                self.subtotal += Menu.menuItems[Menu.krabbyPattyMenuItems[3]]

            elif subMenuItem == Menu.krabbyPattyMenuItems[1] or subMenuItem == Menu.krabbyPattyMenuItems[4]:
                self.items.append(Menu.krabbyPattyMenuItems[4])
                self.subtotal += Menu.menuItems[Menu.krabbyPattyMenuItems[4]]

            else:
                self.items.append(Menu.krabbyPattyMenuItems[5])
                self.subtotal += Menu.menuItems[Menu.krabbyPattyMenuItems[5]]

            wantsCheese = Sentry.getValidUserInput(Menu.seaCheeseMenuText, ["Yes", "No", "Y", "N"])

            if wantsCheese == "Yes" or wantsCheese == "Y":
                self.items.append("w/ Sea Cheese")
                self.subtotal += Menu.menuItems["w/ Sea Cheese"]

        elif userInput == "Cb" or userInput == "Coral Bits":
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

        elif userInput == "Km" or userInput == "Krabby Meal":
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

        elif userInput == "Ssd" or userInput == "Salty Sea Dog":
            self.items.append("Salty Sea Dog")
            self.subtotal += Menu.menuItems["Salty Sea Dog"]

        elif userInput == "Fl" or userInput == "Footlong":
            self.items.append("Footlong")
            self.subtotal += Menu.menuItems["Footlong"]

        elif userInput == "Ssp" or userInput == "Sailor's Surprise":
            self.items.append("Sailor's Surprise")
            self.subtotal += Menu.menuItems["Sailor's Surprise"]
            
        elif userInput == "Gl" or userInput == "Golden Loaf":
            userInput = Sentry.getValidUserInput(Menu.sauceMenuText, ["Y", "N", "Yes", "No"])

            if userInput == "Y" or userInput == "Yes":
                self.items.append("Golden Loaf w/ Sauce")
                self.subtotal += Menu.menuItems["Golden Loaf w/ Sauce"]

            elif userInput == "N" or userInput == "No":
                self.items.append("Golden Loaf")
                self.subtotal += Menu.menuItems["Golden Loaf"]

        elif userInput == "Kr" or userInput == "Kelp Rings":
            userInput = Sentry.getValidUserInput(Menu.saltySauceMenuText, ["Y", "N", "Yes", "No"])

            if userInput == "Y" or userInput == "Yes":
                self.items.append("Kelp Rings w/ Salty Sauce")
                self.subtotal += Menu.menuItems["Kelp Rings w/ Salty Sauce"]

            elif userInput == "N" or userInput == "No":
                self.items.append("Kelp Rings")
                self.subtotal += Menu.menuItems["Kelp Rings"]

        elif userInput == "Ss" or userInput == "Seafoam Soda":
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
            
        elif userInput == "Ks" or userInput == "Kelp Shake":
            self.items.append("Kelp Shake")
            self.subtotal += Menu.menuItems["Kelp Shake"]

        else:
            print(f"Error: Unhandled menu item '{userInput}'")

    # Prints the order
    def printOrder(self): 
        for item in self.items:
            print(f"    [{Menu.longToShort[item]}] {item}")

        discountedTotal = self.subtotal

        if bool(self.hasDiscount()) == True:
            print("    Discount Applied")
            discountedTotal *= 0.9

        print(f"    Subtotal: ${discountedTotal:.2f}")


    # Removes an item from the order
    def removeItem(self):
        self.printOrder()

        validInputs = self.items.copy()

        for item in self.items:
            validInputs.append(Menu.longToShort[item])

        userInput = Sentry.getValidUserInput("What item do you want to remove? ", validInputs)

        if userInput in self.items:
            self.items.remove(userInput)
            self.subtotal -= Menu.menuItems[userInput]
        else:
            self.items.remove(Menu.shortToLong[userInput])
            self.subtotal -= Menu.menuItems[Menu.shortToLong[userInput]]

    # Returns a list of all of the full names of items in the order
    def getItems(self) -> list[str]:
        return self.items

    # Returns the subtotal of the order with discount applied
    def getSubtotal(self) -> float:
        if self.hasDiscount():
            return round(self.subtotal * 0.9, 2)
        else:
            return self.subtotal
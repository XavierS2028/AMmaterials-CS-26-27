# KrustyKrabFinal.py

from Order import Order
from enum import Enum

# Sentry Class
class Sentry:
    def getValidUserResponse(question: str, validInputs: list[str]) -> str:
        userInput = input(question).strip().title()

        while not userInput in validInputs:
            print(f"Arg! Ye must be a wee bit confused in yer noggin.\nLet's try that again.")
            userInput = input(question).title().strip()
        
        return userInput

# Order List Class
class Orders:
    def __init__(self):
        self.orders = list[Order]

    def addNewOrder(self):
        order = Order()

        doneWithOrder = Sentry.getValidUserResponse("Do ye desire to add something to yer order?\n> ", ["Y", "N"])

        while not doneWithOrder == "Y":
            newItemName = Sentry.getValidUserResponse(menuString)

        self.orders.append(order)

        
    def editOrder(orderNumber: int):
        return

    

# What is asked at the beginning of the main loop each time
topLevelQuestion = "What do ye want to do now?\n1 - Add Order\n2 - Edit Order\n3 - PAY!\n>"

menuString = f"""
==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ====
KrabbyPatty                        |    Meals
    KrabbyPatty .......... $1.25   |        KrabbyMeal .......... $3.50
        w/ SeaCheese ..... $1.50   |        DoubleKrabbyMeal .... $3.75
    DoubleKrabbyPatty .... $2.00   |        TripleKrabbyMeal .... $4.00
        w/ SeaCheese ..... $2.25   |        
    TripleKrabbyPatty .... $3.00   |    SaltySeaDog ............. $1.25
        w/ SeaCheese ..... $3.25   |    Footlong ................ $2.00
                                   |    SailorsSurprise ......... $3.00
Coral Bits                         |    GoldenLoaf .............. $2.00
    Small ................ $1.00   |        w/ Sauce ............ $2.50
    Medium ............... $1.25   |    
    Large ................ $1.50   |    KelpShake ............... $2.00
                                   |    
Kelp Rings ............... $1.50   |    SeafoamSoda
    w/ SaltySauce ........ $0.50   |        Small ............... $1.00
                                   |        Medium .............. $1.25
                                   |        Large ............... $1.50
                                   |
==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ==== ====
"""

''' GLOBAL VARIABLES '''
userTopLevelChoice = -1
orders = Orders()

menuItems = {
    "Krabby Patty": 1.25,
    "Double Krabby Patty": 1.50,
    "Triple Krabby Patty": 3.00,
    "Small Coral Bits": 1.00,
    "Medium Coral Bits": 1.25,
    "Large Coral Bits": 1.50,
     
}
''' END GLOBAL VARIABLES '''

print("Welcome to the Krusty Krab!", menuString)

userTopLevelChoice = int(Sentry.getValidUserResponse(topLevelQuestion, ["1", "2", "3"]))

# While the user doesn't want to check out
while not userTopLevelChoice == 3:
    # Add New Order
    if userTopLevelChoice == 1:
        orders.addNewOrder()

    # Edit Existing Order
    else:
        break


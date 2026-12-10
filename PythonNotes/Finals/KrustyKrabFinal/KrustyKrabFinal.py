# KrustyKrabFinal.py

from OrderList import OrderList
from Sentry import Sentry
    

# What is asked at the beginning of the main loop each time
topLevelQuestion = "What do ye want to do now?\n1 - Add Order\n2 - Edit Order\n3 - PAY!\n> "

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
orders = OrderList()
''' END GLOBAL VARIABLES '''

print("Welcome to the Krusty Krab!")
print(menuString)

userTopLevelChoice = "Add Order"

# While the user doesn't want to check out
while not userTopLevelChoice == "3" or userTopLevelChoice == "Pay":
    orders.printOrders()

    # Add New Order
    if userTopLevelChoice == "1" or userTopLevelChoice == "Add Order":
        orders.appendOrder()

    # Edit Existing Order
    else:
        validInputs = [str(i + 1) for i in range(len(orders.orders))]
        orderIDToModify = int(Sentry.getValidUserInput("Which order do you want to modify? ", validInputs))

        orders.orders[orderIDToModify - 1].printOrder()

        actionQuestion = """How would you like to modify this order?
    [A] Add Item
    [R] Remove Item
    [D] Delete Order
    [N] Nevermind
>>> """
        actionResponses = ["A", "R", "D", "N", "Add Item", "Remove Item", "Delete Order", "Nevermind"]
        userAction = Sentry.getValidUserInput(actionQuestion, actionResponses)

        # Add Item
        if userAction == actionResponses[0] or userAction == actionResponses[4]:
            orders.orders[orderIDToModify - 1].addItem()
        # Remove Item
        elif userAction == actionResponses[1] or userAction == actionResponses[5]:
            orders.orders[orderIDToModify - 1].removeItem()
        # Delete Order
        elif userAction == actionResponses[2] or userAction == actionResponses[6]:
            orders.orders.pop(orderIDToModify - 1)
        # Nevermind
        elif userAction == actionResponses[3] or userAction == actionResponses[7]:
            pass

    userTopLevelChoice = Sentry.getValidUserInput(topLevelQuestion, ["1", "2", "3", "Add Order", "Edit Order", "Pay"]).strip().title()
    

# Checkout Time
orders.printOrders()
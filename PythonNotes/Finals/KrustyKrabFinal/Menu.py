# Menu.py

from bidict import bidict

class Menu:
    # Top Level Menu Text
    topLevelMenuText = f"""
    What would ye like to order?

            ==== Entrees ====
    [KP] Krabby Patty       -> Options
    [KM] Krabby Meal        -> Options

    [SSD] Salty Sea Dog     -> $1.25
    [FL]  Footlong          -> $2.00
    [SSP] Sailor's Surprise -> 3.00
    [GL]  Golden Loaf       -> $2.00

            ==== SIDES ====
    [CB] Coral Bits         -> Options
    [KR] Kelp Rings        -> $1.50

            ==== DRINKS ====
    [SS] Seafoam Soda      -> Options
    [KS] Kelp Shake        -> $2.00

    >>> """

    # Dictionary of the item abbreviations to the full names of the items
    # Gets cloned into the bidirectional dictionaries
    nameDict = {
        "Skp": "Single Krabby Patty",
        "Dkp": "Double Krabby Patty",
        "Tkp": "Triple Krabby Patty",
        "Wsc": "w/ Sea Cheese",
        "Skm": "Single Krabby Meal",
        "Dkm": "Double Krabby Meal",
        "Tkm": "Triple Krabby Meal",
        "Ssd": "Salty Sea Dog",
        "Fl":  "Footlong",
        "Ssp": "Sailor's Surprise",
        "Gl":  "Golden Loaf",
        "Gls": "Golden Loaf w/ Sauce",
        "Scb": "Small Coral Bits",
        "Mcb": "Medium Coral Bits",
        "Lcb": "Large Coral Bits",
        "Kr":  "Kelp Rings",
        "Krs": "Kelp Rings w/ Salty Sauce",
        "Sss": "Small Seafoam Soda",
        "Mss": "Medium Seafoam Soda",
        "Lss": "Large Seafoam Soda",
        "Ks":  "Kelp Shake"
    }

    shortToLong = bidict(nameDict)     # Goes from the item abbreviations to full item names
    longToShort = shortToLong.inverse  # Goes from the full item names to item abbreviations

    topLevelMenuItems = ["Kp", "Cb", "Km", "Ssd", "Fl", "Ssp" "Gl", "Kr", "Ss", "Ks"]
    topLevelMenuItems += [
        "Krabby Patty",
        "Coral Bits",
        "Krabby Meal",
        "Salty Sea Dog",
        "Footlong",
        "Sailor's Surprise",
        "Golden Loaf",
        "Kelp Rings",
        "Seafoam Soda",
        "Kelp Shake"
    ]

    krabbyPattyMenuItems = ["S", "D", "T"]
    krabbyPattyMenuItems += [
        "Single Krabby Patty",
        "Double Krabby Patty",
        "Triple Krabby Patty"
    ]

    coralBitsMenuItems = ["S", "M", "L"]
    coralBitsMenuItems += [
        "Small Coral Bits",
        "Medium Coral Bits",
        "Large Coral Bits"
    ]

    krabbyMealMenuItems = ["S", "D", "T"]
    krabbyMealMenuItems += [
        "Single Krabby Meal",
        "Double Krabby Meal",
        "Triple Krabby Meal"
    ]

    seafoamSodaMenuItems = ["S", "M", "L"]
    seafoamSodaMenuItems += [
        "Small Seafoam Soda",
        "Medium Seafoam Soda",
        "Large Seafoam Soda"
    ]

    # Item Size Menus
    krabbyPattyMenuText = f"""
    And what size do ye want?
        [S] Single Krabby Patty  -> $1.25
        [D] Double Krabby Patty  -> $2.00
        [T] Triple Krabby Patty  -> $3.00
    >>> """

    coralBitsMenuText = f"""
    And what size do ye want?
        [S] Small Coral Bits   -> $1.00
        [M] Medium Coral Bits  -> $1.25
        [L] Large Coral Bits   -> $1.50
    >>> """

    krabbyMealMenuText = f"""
    And what size do ye want?
        [S] Single Krabby Meal  -> $3.50
        [D] Double Krabby Meal  -> $3.75
        [T] Triple Krabby Meal  -> $4.00
    >>> """

    seafoamSodaMenuText = f"""
    And what size do ye want?
        [S] Small Seafoam Soda   -> $1.00
        [M] Medium Seafoam Soda  -> $1.25
        [L] Large Seafoam Soda   -> $1.50
    >>> """

    # Sauces and Toppings Menus
    seaCheeseMenuText = f"""
    Would ye like to add some sea cheese? ($0.50) (Yes / No)
    >>> """

    saltySauceMenuText = f"""
    Would ye like to add some salty sauce to yer kelp rings? ($0.50) (Y/N)
    >>> """

    sauceMenuText = f"""
    Would ye like to add some sauce to yer golden loaf? ($0.50) (Y/N)
    >>> """

    # A dictionary of menu items and their prices
    menuItems = {
        # All Krabby Patties have option of "Sea Cheese" add 50 cents
        "Single Krabby Patty": 1.25,
        "Double Krabby Patty": 2.00,
        "Triple Krabby Patty": 3.00,

        "w/ Sea Cheese": 0.50,

        "Small Coral Bits": 1.00,
        "Medium Coral Bits": 1.25,
        "Large Coral Bits": 1.50,

        "Kelp Rings": 1.50,  # Option of "Salty Sauce" add 50 cents
        "Kelp Rings w/ Salty Sauce": 2.00,

        "Single Krabby Meal": 3.50,
        "Double Krabby Meal": 3.75,
        "Triple Krabby Meal": 4.00,

        "Salty Sea Dog": 1.25,
        "Footlong": 2.00,
        "Sailor's Surprise": 3.00,
        "Golden Loaf": 2.00,          # Option of "Sauce" add 50 cents
        "Golden Loaf w/ Sauce": 2.50,

        "Kelp Shake": 2.00,

        "Small Seafoam Soda": 1.00,
        "Medium Seafoam Soda": 1.25,
        "Large Seafoam Soda": 1.50
    }
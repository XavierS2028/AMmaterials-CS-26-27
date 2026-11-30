# Menu.py

class Menu:
    # Top Level Menu Text
    topLevelMenuText = f"""
    What would ye like to order?

          ==== Entrees ====
    Krabby Patty      -> Options
    Coral Bits        -> Options
    Krabby Meal       -> Options

    Salty Sea Dog     -> $1.25
    Footlong          -> $2.00
    Sailor's Surprise -> 3.00
    Golden Loaf       -> $2.00

           ==== SIDES ====
    Kelp Rings        -> $1.50

          ==== DRINKS ====
    Seafoam Soda      -> Options
    Kelp Shake        -> $2.00

    >>> """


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
    Would ye like to add some sea cheese? ($0.50) (Y/N)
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
        "Krabby Patty": 1.25,
        "Double Krabby Patty": 2.00,
        "Triple Krabby Patty": 3.00,

        "Small Coral Bits": 1.00,
        "Medium Coral Bits": 1.25,
        "Large Coral Bits": 1.50,

        "Kelp Rings": 1.50,  # Option of "Salty Sauce" add 50 cents

        "Krabby Meal": 3.50,
        "Double Krabby Meal": 3.75,
        "Triple Krabby Meal": 4.00,

        "Salty Sea Dog": 1.25,
        "Footlong": 2.00,
        "Sailor's Surprise": 3.00,
        "Golden Loaf": 2.00,          # Option of "Sauce" add 50 cents

        "Kelp Shake": 2.00,

        "Small Seafoam Soda": 1.00,
        "Medium Seafoam Soda": 1.25,
        "Large Seafoam Soda": 1.50
    }
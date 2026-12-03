"""
menu_item.py  -  Campus Cafe (CSC 242, Role 1)

Contains:
    MenuItem            - one product on the menu
    create_menu()       - builds the fixed cafe menu (a Python list)
    find_menu_item()    - case-insensitive SEQUENTIAL SEARCH of the menu

Prices are stored in integer CENTS (e.g. $4.50 -> 450) so we never get
floating-point rounding errors like 0.1 + 0.2 = 0.30000000000000004.
"""


class MenuItem:
    """One product the cafe sells. Treated as read-only after creation."""

    def __init__(self, name, price_cents, prep_time):
        # Validate first, so a broken MenuItem can never exist.
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Menu item name must be a non-empty string.")
        if not isinstance(price_cents, int) or price_cents < 0:
            raise ValueError("price_cents must be a non-negative integer.")
        if not isinstance(prep_time, int) or prep_time <= 0:
            raise ValueError("prep_time must be a positive integer (minutes).")

        self.name = name.strip()
        self.price_cents = price_cents
        self.prep_time = prep_time

    def __str__(self):
        # divmod(450, 100) -> (4, 50)  ->  "$4.50"
        dollars, cents = divmod(self.price_cents, 100)
        return f"{self.name:<12} ${dollars}.{cents:02d}   {self.prep_time} min"

    def __repr__(self):
        # Shown when you print a list of MenuItems - handy for debugging.
        return f"MenuItem({self.name!r}, {self.price_cents}, {self.prep_time})"


def create_menu():
    """Return a NEW list of the cafe's fixed menu items.

    Values are chosen to match the team test plan:
        Latte + Muffin       = 500 + 350 = 850 cents, 4 + 1 = 5 minutes
        Matcha               = 3 minutes
        Sandwich + Coffee    = 5 + 2 = 7 minutes
    """
    return [
        MenuItem("Coffee", 250, 2),
        MenuItem("Latte", 500, 4),
        MenuItem("Matcha", 475, 3),
        MenuItem("Muffin", 350, 1),
        MenuItem("Sandwich", 750, 5),
        MenuItem("Tea", 200, 2),
    ]


def find_menu_item(menu, name):
    """Sequential (linear) search: return the matching MenuItem, or None.

    - Case-insensitive and ignores extra spaces ("  LATTE " finds "Latte").
    - Time: O(m) where m = number of menu items (worst case checks every one).
    - Extra space: O(1) (only a couple of variables, no copies of the list).
    """
    if not isinstance(name, str):
        return None

    target = name.strip().lower()
    if target == "":
        return None

    # Look at each item one by one, front to back.
    for item in menu:
        if item.name.lower() == target:
            return item        # found it -> stop early
    return None                # checked everything, no match

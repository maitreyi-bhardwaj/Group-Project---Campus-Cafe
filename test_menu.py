# Maitreyi Bhardwaj
# CSC 242
# Campus Cafe - Test file

"""
This program tests the MenuItem class and functions
from menu_item.py.

Tests include:
1. Creating a valid menu item
2. Displaying menu items with correct prices
3. Rejecting invalid menu items
4. Creating and displaying the cafe menu
5. Searching for a valid menu item
6. Searching with different capitalization and spaces
7. Searching for an item that does not exist
8. Handling empty or invalid search input
9. Searching an empty menu
10. Checking the Latte and Muffin team requirements
11. Checking that create_menu returns a new list
"""

from menu_item import MenuItem, create_menu, find_menu_item


def test_menu():

    # TEST 1: Create a valid menu item
    print("\nTEST 1: Create a valid menu item")

    item = MenuItem("Latte", 500, 4)
    print(item)

    if item.name == "Latte" and item.price_cents == 500 and item.prep_time == 4:
        print("PASS - Menu item created with correct information.")
    else:
        print("FAIL - Menu item information is incorrect.")

    # TEST 2: Display menu item prices
    print("\nTEST 2: Display menu item prices")

    matcha = MenuItem("Matcha", 475, 3)
    cookie = MenuItem("Cookie", 205, 1)

    print(matcha)
    print(cookie)

    if "$4.75" in str(matcha) and "$2.05" in str(cookie):
        print("PASS - Prices are formatted correctly.")
    else:
        print("FAIL - Price formatting is incorrect.")

    # TEST 3: Reject invalid menu items
    print("\nTEST 3: Reject invalid menu items")

    try:
        MenuItem("", 500, 4)
        print("FAIL - Empty name was accepted.")
    except ValueError as e:
        print(f"PASS - Empty name rejected: {e}")

    try:
        MenuItem("Latte", -1, 4)
        print("FAIL - Negative price was accepted.")
    except ValueError as e:
        print(f"PASS - Negative price rejected: {e}")

    try:
        MenuItem("Latte", 4.50, 4)
        print("FAIL - Float price was accepted.")
    except ValueError as e:
        print(f"PASS - Float price rejected: {e}")

    try:
        MenuItem("Latte", 500, 0)
        print("FAIL - Zero prep time was accepted.")
    except ValueError as e:
        print(f"PASS - Zero prep time rejected: {e}")

    # TEST 4: Create and display the cafe menu
    print("\nTEST 4: Create and display the cafe menu")

    menu = create_menu()

    for menu_item in menu:
        print(menu_item)

    if len(menu) == 6:
        print("PASS - Menu contains all 6 items.")
    else:
        print("FAIL - Menu does not contain 6 items.")

    # TEST 5: Search for a valid menu item
    print("\nTEST 5: Search for a valid menu item")

    result = find_menu_item(menu, "Latte")
    print(f"Search result: {result}")

    if result is not None and result.name == "Latte":
        print("PASS - Latte found successfully.")
    else:
        print("FAIL - Latte was not found.")

    # TEST 6: Search with different capitalization and spaces
    print("\nTEST 6: Test case-insensitive search and extra spaces")

    result = find_menu_item(menu, "  mAtChA ")
    print(f"Search result: {result}")

    if result is not None and result.name == "Matcha":
        print("PASS - Search ignores capitalization and extra spaces.")
    else:
        print("FAIL - Search did not handle spaces or capitalization.")

    # TEST 7: Search for an item that does not exist
    print("\nTEST 7: Search for a missing menu item")

    result = find_menu_item(menu, "Pizza")
    print(f"Search result: {result}")

    if result is None:
        print("PASS - Missing item correctly returned None.")
    else:
        print("FAIL - Missing item was incorrectly found.")

    # TEST 8: Empty or invalid search input
    print("\nTEST 8: Test empty or invalid search input")

    for search_name in ["", "   ", None]:
        result = find_menu_item(menu, search_name)
        print(f"Search for {search_name!r}: {result}")

        if result is None:
            print("PASS - Invalid search input handled correctly.")
        else:
            print("FAIL - Invalid search input was accepted.")

    # TEST 9: Search an empty menu
    print("\nTEST 9: Search an empty menu")

    result = find_menu_item([], "Latte")
    print(f"Search result: {result}")

    if result is None:
        print("PASS - Empty menu correctly returned None.")
    else:
        print("FAIL - Search returned an unexpected result.")

    # TEST 10: Check Latte and Muffin team requirements
    print("\nTEST 10: Latte and Muffin team requirements")

    latte = find_menu_item(menu, "Latte")
    muffin = find_menu_item(menu, "Muffin")

    total_price = latte.price_cents + muffin.price_cents
    total_prep_time = latte.prep_time + muffin.prep_time

    print(f"Combined price: {total_price} cents")
    print(f"Combined preparation time: {total_prep_time} minutes")

    if total_price == 850 and total_prep_time == 5:
        print("PASS - Team requirements match.")
    else:
        print("FAIL - Team requirements do not match.")

    # TEST 11: Check that create_menu returns a new list
    print("\nTEST 11: Check that create_menu returns a new list")

    menu1 = create_menu()
    menu2 = create_menu()

    if menu1 is not menu2:
        print("PASS - Each call creates a new list.")
    else:
        print("FAIL - Both calls returned the same list.")

    print("\n========== ALL TESTS COMPLETED ==========")


if __name__ == "__main__":
    test_menu()

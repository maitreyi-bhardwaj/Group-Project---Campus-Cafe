"""test_menu.py - tests for menu_item.py (Role 1).  Run: python -m unittest test_menu.py -v"""

import unittest
from menu_item import MenuItem, create_menu, find_menu_item


class TestMenuItem(unittest.TestCase):

    def test_create_valid_item(self):
        item = MenuItem("Latte", 500, 4)
        self.assertEqual(item.name, "Latte")
        self.assertEqual(item.price_cents, 500)
        self.assertEqual(item.prep_time, 4)

    def test_str_formats_dollars(self):
        self.assertIn("$4.75", str(MenuItem("Matcha", 475, 3)))
        self.assertIn("$2.05", str(MenuItem("Cookie", 205, 1)))  # leading zero on cents

    def test_invalid_items_rejected(self):
        with self.assertRaises(ValueError):
            MenuItem("", 500, 4)          # empty name
        with self.assertRaises(ValueError):
            MenuItem("Latte", -1, 4)      # negative price
        with self.assertRaises(ValueError):
            MenuItem("Latte", 4.50, 4)    # float price (must be cents)
        with self.assertRaises(ValueError):
            MenuItem("Latte", 500, 0)     # zero prep time


class TestMenuSearch(unittest.TestCase):

    def setUp(self):
        self.menu = create_menu()

    def test_valid_lookup(self):
        self.assertEqual(find_menu_item(self.menu, "Latte").name, "Latte")

    def test_case_and_spaces_ignored(self):
        self.assertEqual(find_menu_item(self.menu, "  mAtChA ").name, "Matcha")

    def test_missing_item_returns_none(self):
        self.assertIsNone(find_menu_item(self.menu, "Pizza"))

    def test_empty_or_bad_input_returns_none(self):
        self.assertIsNone(find_menu_item(self.menu, ""))
        self.assertIsNone(find_menu_item(self.menu, "   "))
        self.assertIsNone(find_menu_item(self.menu, None))

    def test_empty_menu_returns_none(self):
        self.assertIsNone(find_menu_item([], "Latte"))

    def test_latte_plus_muffin_matches_team_plan(self):
        latte = find_menu_item(self.menu, "latte")
        muffin = find_menu_item(self.menu, "muffin")
        self.assertEqual(latte.price_cents + muffin.price_cents, 850)
        self.assertEqual(latte.prep_time + muffin.prep_time, 5)

    def test_create_menu_returns_new_list_each_time(self):
        self.assertIsNot(create_menu(), create_menu())


if __name__ == "__main__":
    unittest.main()

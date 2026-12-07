# Sujin Kim
# CSC 242 Python Data Structures • Fall 2026
# Group Project
# Order Unit Tests

"""
test_order.py
-------------
Unit tests for the Order class in order.py using Python's unittest module.
Verifies order initialization, adding menu items, total price and prep time
calculations, string formatting, and edge-case handling.
"""


import unittest
from order import Order

try:
    from menu_item import MenuItem
except ImportError:
    #Fallback stub for independent testing before menu_item.py is merged
    class MenuItem:
        def __init__(self, name, price_cents, prep_time):
            self.name = name
            self.price_cents = price_cents
            self.prep_time = prep_time


class TestOrder(unittest.TestCase):
    def setUp(self):
        self.coffee = MenuItem("Coffee", 300, 2)
        self.latte = MenuItem("Latte", 500, 4)
        self.muffin = MenuItem("Muffin", 350, 1)

    def test_empty_order(self):
        """Test zero items: should total 0 cents and 0 minutes"""
        order = Order(101, "David")
        self.assertEqual(order.status, "pending")
        self.assertEqual(order.calculate_total(), 0)
        self.assertEqual(order.calculate_prep_time(), 0)
        self.assertIn("(No items)", str(order))

    def test_single_item(self):
        """Test one item"""
        order = Order(102, "Jen")
        order.add_item(self.coffee)
        self.assertEqual(order.calculate_total(), 300)
        self.assertEqual(order.calculate_prep_time(), 2)

    def test_multiple_items_latte_and_muffin(self):
        """Required test case: Latte + Muffin must total 850 cents and 5 minutes"""
        order = Order(103, "Ryan")
        order.add_item(self.latte)
        order.add_item(self.muffin)
        self.assertEqual(order.calculate_total(), 850)
        self.assertEqual(order.calculate_prep_time(), 5)

        receipt = str(order)
        self.assertIn("Order #103 - Ryan", receipt)
        self.assertIn("$8.50", receipt)
        self.assertIn("5 min", receipt)

    def test_repeated_items_and_no_mutation(self):
        """Test repeated items for quantities and ensure MenuItem is not  mutated"""
        order = Order(104, "Rachel")
        order.add_item(self.coffee)
        order.add_item(self.coffee)

        self.assertEqual(len(order.items), 2)
        self.assertEqual(order.calculate_total(), 600)
        self.assertEqual(order.calculate_prep_time(), 4)

        #Verify shared MenuItem object was not modified
        self.assertEqual(self.coffee.price_cents, 300)
        self.assertEqual(self.coffee.prep_time, 2)

    def test_invalid_inputs(self):
        """Test invalid order initialization and adding None"""
        with self.assertRaises(ValueError):
            Order(0, "David")
        with self.assertRaises(ValueError):
            Order(105, " ")

        order = Order(105, "Andrew")
        with self.assertRaises(ValueError):
            order.add_item(None)

if __name__ == "__main__":
    unittest.main()

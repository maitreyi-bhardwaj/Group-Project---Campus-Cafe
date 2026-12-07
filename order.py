# Sujin Kim
# CSC 242 Python Data Structures • Fall 2026
# Group Project
"""
order.py
--------
Defines the Order class representing a single customer order in Campus Cafe.
Stores order ID, customer name, ordered MenuItem objects, and order status.
Provides methods to add items, calculate total cost and preparation time,
and format the order details as a readable string.
"""


class Order:
    """Represent a single customer order in the Campus Cafe"""

    def __init__(self, order_id: int, customer_name: str):
        if not isinstance(order_id, int) or order_id <= 0:
            raise ValueError("order_id must be a positive integer")
        if not isinstance(customer_name, str) or not customer_name.strip():
            raise ValueError("customer_name must be a non-empty string")

        self.order_id = order_id
        self.customer_name = customer_name.strip()
        self.items = []     #List of MenuItem objects
        self.status = "pending"

    def add_item(self, item):
        """
        Add a MenuItem object to the order without mutating it
        Repeated items are allowed to represent quantities
        """
        if item is None:
            raise ValueError("Cannot add None as a menu item")
        self.items.append(item)

    def calculate_total(self):
        """
        Calculate total price in cents
        Time Complexity: O(k) where k is the number of items in the order
        Auxiliary Space Complexity: O(1)
        """
        total_cents = 0
        for item in self.items:
            total_cents += item.price_cents
        return total_cents

    def calculate_prep_time(self):
        """
        Calculate total preparation time in minutes
        Time Complexity: O(k) where k is the number of items in the order
        Auxiliary Space Complexity: O(1)
        """
        total_minutes = 0
        for item in self.items:
            total_minutes += item.prep_time
        return total_minutes

    def __str__(self):
        """Return a formatted, readable receipt string with prices in dollars"""
        lines = [f"Order #{self.order_id} - {self.customer_name} [{self.status.upper()}]"]

        if not self.items:
            lines.append("(No items)")
        else:
            for item in self.items:
                price_dollars = item.price_cents / 100
                lines.append(f" - {item.name}: ${price_dollars:.2f} ({item.prep_time} min)")

        total_dollars = self.calculate_total() / 100
        total_prep = self.calculate_prep_time()
        lines.append(f"Total: ${total_dollars:.2f} / Est. Prep: {total_prep} min")
        return "\n".join(lines)

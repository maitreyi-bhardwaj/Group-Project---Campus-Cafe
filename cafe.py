#Maggie Gass
#CSC 242
#Campus Cafe 

'''
This program contains the Cafe class that connects everything together. 
This class manages how orders move through the application. 
this is part of 2 files. cafe.py and test_cafe.py

Main instance variables:
self.menu - a list that stores menu items 
self.pending_orders - a deque that stores orders waiting to be fufilled
self.completed_orders - a list that stores orders that have been fufilled
self.next_order_id - an integer that assigns unique order ids to each order

Note: pending orders are FIFO

Time space complexity: 
1. find_menu_item - O(n) where n is the number of items in the menu, because we may have to traverse the entire menu to find a specific item.
- space complexity is O(1) because we are not using any additional data structures that grow with the input size.
2. place_order - O(n+m) where n is the number of items in the menu and m is the number of items in the order. We may have to traverse the entire menu for each item in the order to validate it.
- space complexity is O(m) because we are storing the validated items in a list that grows with the number of items in the order.
3. peek_next_order - O(1) because we are simply accessing the first element of the deque.
- space complexity is O(1) because we are not using any additional data structures that grow with the input size.
4. fulfill_next_order - O(1) because we are simply removing the first element of the deque and appending it to the completed orders list.
- space complexity is O(1) because we are not using any additional data structures that grow with the input size.
5. estimate_wait - O(k) where k is the number of pending orders. We may have to traverse the entire pending orders deque to calculate the total wait time for a specific order.
- space complexity is O(1) because we are not using any additional data structures that grow with the input size.
6. show_menu - O(n) where n is the number of items in the menu, because we may have to traverse the entire menu to format it for display.
- space complexity is O(n) because we are creating a list of strings that grows with the number of items in the menu.
7. show_pending_orders - O(k) where k is the number of pending orders, because we may have to traverse the entire pending orders deque to format it for display.
- space complexity is O(k) because we are creating a list of strings that grows with the number of pending orders.
8. show_completed_orders - O(c) where c is the number of completed orders, because we may have to traverse the entire completed orders list to format it for display.
- space complexity is O(c) because we are creating a list of strings that grows with the number of completed orders.
9. daily_summary - O(c) where c is the number of completed orders, because we may have to traverse the entire completed orders list to generate the summary report.
- space complexity is O(1) because we are not using any additional data structures that grow with the input size.       
'''

from collections import deque
from order import Order
from menu_item import create_menu, find_menu_item
from reports import daily_summary

class Cafe:

    def __init__(self):
        self.menu = create_menu()  # Use the create_menu function to initialize the menu
        self.pending_orders = deque()
        self.completed_orders = []
        self.next_order_id = 101

    def find_menu_item(self, name): 
        return find_menu_item(self.menu, name)  # Use the find_menu_item function to locate a menu item by name
       
    def place_order(self, customer_name, item_names):
        if not customer_name.strip():
            raise ValueError("Invalid order: Customer name cannot be empty.")
        if not item_names:
            raise ValueError("Invalid order: An order must include at least one item.")

        #validate each requested menu item
        validated_items = []
        for name in item_names:
            item = self.find_menu_item(name)

            if item is None:
                raise ValueError(f"Invalid order: Item '{name}' not found in the menu.")

            validated_items.append(item)

        order = Order(self.next_order_id, customer_name) #create order using Sujin's constructor
        
        #add the validated MenuItem objects here. Loop through validated_items and call order.add_item(item)
        for item in validated_items:
            order.add_item(item)

        self.pending_orders.append(order) #append the order to the pending queue.
        self.next_order_id += 1 #increment next_order_id and return the new order. 
        return order

    def peek_next_order(self):
        #lets you see which order is next without removing it. 
        if not self.pending_orders:
            return None
        return self.pending_orders[0]

    def fulfill_next_order(self):#transfers an order from the pending queue to the completed list. 
        if not self.pending_orders: #check if queue is empty
            return None
        order = self.pending_orders.popleft() #remove front order, update order status
        order.status = "completed"
        self.completed_orders.append(order) #append to completed list
        return order 

    def estimate_wait(self, order_id):
        total_time = 0 #accumulator initialized to zero.
        for order in self.pending_orders: #loop through the pending queue.
            total_time += order.calculate_prep_time() #accumulates the prep time for each order in the pending queue.
            if order.order_id == order_id: #conditional that checks whether you've reached the requested order.
                return total_time 
        return None #if the order is missing, return None. Otherwise returns integer minutes.
        
    def show_menu(self):
        if not self.menu:
            return "Menu is empty."
        result = []
        for item in self.menu:
            result.append(str(item))
        return "\n".join(result)

    def show_pending_orders(self):  #traverse pending orders and format each one
        if not self.pending_orders:
            return "No pending orders."
        result = [] 

        for order in self.pending_orders:
            result.append(str(order))
        return "\n".join(result)
            
    def show_completed_orders(self): #print completed orders 
        if not self.completed_orders:
            return "No completed orders."
        result = []
        for order in self.completed_orders:
            result.append(str(order))
        return "\n".join(result)
        

    def daily_summary(self):
        return daily_summary(self.completed_orders, len(self.pending_orders))  #call the daily_summary function from reports.py and pass the completed orders list and the number of pending orders.
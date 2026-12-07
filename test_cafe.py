#Maggie Gass
#CSC 242
#Campus Cafe - Test file

'''
This program contains the tests for the Cafe class in the cafe.py file. 
Test cases include:
1. Displaying the menu
2. Placing a valid order (Maggie places an order for Matcha and Sandwich)
3. Placing an order with an invalid item (Charlotte tries to order Coke Zero)
4. Estimating wait time for an order
5. Placing additional valid orders and displaying pending orders
6. Fulfilling the next order, displaying completed orders, and showing remaining pending orders
7. Estimating wait time for orders after fulfilling
8. Adding another order and testing peeking at the next order
9. Empty queue to test boundary cases (peeking, fulfilling, and estimating wait time for non-existent orders) 
10. Empty customer name
11. Empty order
12. Daily Summary Report
    


'''

from cafe import Cafe

def test_cafe():
    cafe = Cafe()

#Test 1: Display the Menu
    print("TEST 1: Display the Menu")
    print(cafe.show_menu())

#Test 2: Place a valid order
    print("\nTEST 2: Place a valid order")
    order = cafe.place_order("Maggie", ["Matcha", "Sandwich"])
    print(order)

#Test 3: Place an order with an invalid item
    print("\nTEST 3: Place an order with an invalid item")
    try:
        cafe.place_order("Charlotte", ["Coke Zero", "Muffin"])
    except ValueError as e:
        print(f"PASS - Expected error: {e}")
    else:
        print("FAIL - Invalid order not caught.")

#Test 4: Estimate wait time for an order
    print("\nTEST 4: Estimate wait time")
    print(f"Estimated wait time for order {order.order_id}: {cafe.estimate_wait(order.order_id)}")

#Test 5: Place additional valid orders and display pending orders
    print("\nTEST 5: Place additional valid orders and display pending orders")
    order2 = cafe.place_order("Sujin", ["Latte", "Muffin"])
    order3 = cafe.place_order("Camille", ["Coffee"])

    print(f"Pending orders: {cafe.show_pending_orders()}")

#Test 6: Fulfill next order, display completed orders, and show remaining orders
    print("\nTEST 6: Fulfill next order, display completed orders, and show remaining orders")
    completed = cafe.fulfill_next_order()

    print(f"Completed order: {completed}")
    print(f"Completed orders: {cafe.show_completed_orders()}")
    print(f"Remaining pending orders: {cafe.show_pending_orders()}")

#Test 7: Estimate wait time for orders after fulfilling
    print("\nTEST 7: Estimating wait time for orders after fulfilling")
    print(f"Estimated wait time for order 2 {order2.order_id}: {cafe.estimate_wait(order2.order_id)}")
    print(f"Estimated wait time for order 3 {order3.order_id}: {cafe.estimate_wait(order3.order_id)}")
    print("Fulfilling order 2...")
    cafe.fulfill_next_order()
    print(f"Estimated wait time for order 3 after fulfilling order 2: {order3.order_id}: {cafe.estimate_wait(order3.order_id)}")

#Test 8: Add another order and test peeking at the next order
    print("\nTEST 8: Add another order and test peeking at the next order")
    print("Adding a new order for Alex with Tea and Muffin...")
    order4 = cafe.place_order("Alex", ["Tea", "Muffin"])
    print(f"Next order to be fulfilled: {cafe.peek_next_order()}")

    #test if the peeked order matches the newly added order
    if (cafe.peek_next_order() == order3):
        print("PASS - Peek returned the first pending order without removing it.")
    else:
        print("FAIL - Peeked order does not match the newly added order.")
    print("Number of pending orders:", len(cafe.pending_orders))

#Test 9: Empty queue to test boundary cases
    print("\nTEST 9: Empty queue to test boundary cases")
    empty_cafe = Cafe()
    print("Attempting to peek at next order in an empty queue...")
    print(f"Next order: {empty_cafe.peek_next_order()}")
    print("Attempting to fulfill next order in an empty queue...")
    completed_empty = empty_cafe.fulfill_next_order()
    print(f"Completed order: {completed_empty}")
    print("Attempting to estimate wait time for a non-existent order...")
    wait_time_empty = empty_cafe.estimate_wait(999)
    print(f"Estimated wait time for non-existent order: {wait_time_empty}")


#Test 10: Empty customer name
    print("\nTEST 10: Empty customer name")
    try:
        cafe.place_order("", ["Latte"])
    except ValueError as e:
        print(f"PASS - Expected error: {e}")
    else:
        print("FAIL - Empty customer name accepted.")

#Test 11: Empty order
    print("\nTEST 11: Empty order")
    try:
        cafe.place_order("Maggie", [])
    except ValueError as e:
        print(f"PASS - Expected error: {e}")
    else:
        print("FAIL - Empty order accepted.")

#Test 12: Daily Summary Report
    print("\nTEST 12: Daily Summary Report")
    print(cafe.daily_summary())



if __name__ == "__main__":
    test_cafe()

    

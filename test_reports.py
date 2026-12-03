#This is (part of) our group project for CSC 242
#Author: Mikaeel Babar
#Date: 1 December 2026
#Purpose: so that we can test our daily sales report for Campus Cafe
#My input: different lists of completed orders and number of pending orders
#My output: our test results for our daily sales reports

import unittest
from reports import daily_summary
from menu_item import MenuItem
from order import Order

class TestReports(unittest.TestCase):
    def test_empty_report(self): 
        
        #This is my test 1 where we have no completed orders but have 3 orders waiting in our queue
        
        print()
        print("This is my test 1 where I test our daily report with no completed orders")
        print()
        
        completed_orders1 = []
        pending_count1 = 3
        report1 = daily_summary(completed_orders1, pending_count1)  
        print(f"My daily report: {report1}")
        
        print()
        print("Now I must check if my test 1 results are correct")
        
        print(f"Completed orders: {report1['completed_count']}")
        self.assertEqual(report1["completed_count"], 0) 
        
        print(f"Pending orders: {report1['pending_count']}")
        self.assertEqual(report1["pending_count"], 3)
        
        print(f"Total revenue: {report1['total_revenue']}")
        self.assertEqual(report1["total_revenue"], 0)
        
        print(f"Average order value: {report1['average_order']}")
        self.assertEqual(report1["average_order"], 0)
        
        print(f"Most popular item: {report1['most_popular']}")
        self.assertEqual(report1["most_popular"], None)

    def test_single_completed_order(self):
        
        #This is my test 2 where we have 1 completed order and 2 pending orders
        
        print()
        print("This is my test 2 where I test our daily report with 1 completed order")
        print()
        
        latte = MenuItem("Latte", 500, 4)
        muffin = MenuItem("Muffin", 350, 1)
        order1 = Order(101, "Customer 1")
        order1.add_item(latte)
        order1.add_item(muffin)
        order1.status = "completed"
        
        completed_orders2 = [order1]
        pending_count2 = 2
        report2 = daily_summary(completed_orders2, pending_count2)
        print(f"My daily report: {report2}")
        
        print()
        print("Now I must check if my test 2 results are correct")
        
        print(f"Completed orders: {report2['completed_count']}")
        self.assertEqual(report2["completed_count"], 1)
        
        print(f"Pending orders: {report2['pending_count']}")
        self.assertEqual(report2["pending_count"], 2)
        
        print(f"Total revenue: {report2['total_revenue']}")
        self.assertEqual(report2["total_revenue"], 850)
        
        print(f"Average order value: {report2['average_order']}")
        self.assertEqual(report2["average_order"], 850)
        
        print(f"Most popular item: {report2['most_popular']}")
        self.assertEqual(report2["most_popular"], "Latte")

    def test_two_completed_orders(self):
            
        #This is my test 3 where we have 2 completed orders (with some repeated items) and 1 pending order
            
        print()
        print("This is my test 3 where I test our daily report with 2 completed orders")
        print()
            
        latte = MenuItem("Latte", 500, 4)
        coffee = MenuItem("Coffee", 250, 2)
        muffin = MenuItem("Muffin", 350, 1)
        
        order1 = Order(101, "Customer 1")    
        order1.add_item(latte)
        order1.add_item(coffee)
        order1.status = "completed"
        
        order2 = Order(102, "Customer 2")
        order2.add_item(coffee)
        order2.add_item(coffee)
        order2.add_item(muffin)
        order2.status = "completed"
        
        completed_orders3 = [order1, order2]
        pending_count3 = 1
        report3 = daily_summary(completed_orders3, pending_count3)
        
        print(f"My daily report: {report3}")
            
        print()
        print("Now I must check if my test 3 results are correct")
        print(f"Completed orders: {report3['completed_count']}")
        self.assertEqual(report3["completed_count"], 2)
        print(f"Pending orders: {report3['pending_count']}")
        self.assertEqual(report3["pending_count"], 1)
        print(f"Total revenue: {report3['total_revenue']}")
        self.assertEqual(report3["total_revenue"], 1600)
        print(f"Average order value: {report3['average_order']}")
        self.assertEqual(report3["average_order"], 800)
        print(f"Most popular item: {report3['most_popular']}")
        self.assertEqual(report3["most_popular"], "Coffee")
        
if __name__ == "__main__":
    unittest.main()
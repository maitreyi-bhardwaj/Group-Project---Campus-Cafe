#This is (part of) our group project for CSC 242
#Author: Mikaeel Babar
#Date: 1 December 2026
#Purpose: so that we can test our daily sales report for Campus Cafe
#My input: different lists of completed orders and number of pending orders
#My output: our test results for our daily sales reports

import unittest
from reports import daily_summary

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
        
if __name__ == "__main__":
    unittest.main()


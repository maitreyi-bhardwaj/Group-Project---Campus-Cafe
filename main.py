#This is (part of) our group project for CSC 242
#Author: Mikaeel Babar
#Date: 3 December 2026
#Purpose: so that user can interact with our Campus Cafe program
#My input: user's choices / order information
#My output: menu, order information, (est) wait times, daily sales reports

from cafe import Cafe

def main():
    '''
    Here the user can interact with our campus cafe program
    They get to choose what they want to do using our menu options below
    '''

    cafe = Cafe() #creating our cafe object here before user starts using our menu

    print("Welcome to Campus Cafe!!")

    while True:
        print()
        print("1. View menu")
        print("2. Place an order")
        print("3. View pending orders")
        print("4. View next order")
        print("5. Fulfill next order")
        print("6. Estimate waiting time")
        print("7. View completed orders")
        print("8. View daily sales reports")
        print("0. Exit program")
        print()

        choice = input("Please enter your choice: ").strip()

        if choice == "0":
            print("Thank you for using our Campus Cafe!!")
            break
        elif choice == "1":
            print(cafe.show_menu())
        elif choice == "2":
            customer_name = input("Please enter your name: ").strip()
            items = input("Please enter the items you want (but separated by commas!): ").strip()

            item_names = []

            if items != "":
                for item in items.split(","):
                    item_names.append(item.strip())

            try: #We use our Cafe class to check if order is still valid and then we place it
                order = cafe.place_order(customer_name, item_names)
                print("Your order has been placed!!")
                print(order)
            except ValueError as error:
                print(error)

        elif choice == "3":
            print(cafe.show_pending_orders())

        elif choice == "4":
            order = cafe.peek_next_order()

            if order is None:
                print("There are no pending orders")
            else:
                print("Our next order:")
                print(order)

        elif choice == "5":
            order = cafe.fulfill_next_order()

            if order is None:
                print("There are no orders here to fulfill")
            else:
                print("We have fulfilled the order:")
                print(order)

        elif choice == "6":
            try: #making sure here that the user gave (valid) integer for our order id
                order_id = int(input("Please enter order's ID: "))
            except ValueError:
                print("Invalid order ID (please enter an integer!)")
                continue

            wait_time = cafe.estimate_wait(order_id)

            if wait_time is None:
                print("This order is not on our pending list")
            else:
                print(f"The estimated waiting time: {wait_time} mins")

        elif choice == "7":
            print(cafe.show_completed_orders())
        elif choice == "8":
            print(cafe.daily_summary())
        else:
            print("Invalid choice -- Please try again!")

if __name__ == "__main__":
    main()

#My time and space complexity explanation:
#Displaying our fixed number of console options takes O(1) time and O(1) space
#For placing an order I split the user's input and go through each item name
#This part takes O(s) time and O(s) auxiliary space where s is length of the user's input for items
#The actual placing of orders, estimating wait times and generating reports are done by our Cafe class and its helpers
#So the overall complexity of each menu choice also depends on the method being called
#I create my Cafe object outside my while loop so that our orders stay stored between menu choices
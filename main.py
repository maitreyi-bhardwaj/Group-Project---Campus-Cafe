#This is (part of) our group project for CSC 242
#Author: Mikaeel Babar
#Date: 3 December 2026
#Purpose: so that user can interact with our Campus Cafe program
#My input: user's choices / order information
#My output: menu, order information, (est) wait times, daily sales reports

def main():
    '''
    Here the user can interact with our campus cafe program
    They get to choose what they want to do using our menu options below
    '''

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
        elif choice in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            print("tbd")
        else:
            print("Invalid choice -- Please try again!")

if __name__ == "__main__":
    main()
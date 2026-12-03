#This is (part of) our group project for CSC 242
#Author: Mikaeel Babar
#Date: 1 December 2026
#Purpose: I want to calculate daily sales information for our Campus Cafe
#My input: List of completed orders and number of pending orders
#My output: Completed orders count, revenue, average order value, most popular item, pending orders count

def daily_summary(completed_orders, pending_count):
    '''
    This is our group's creative final feature where here we use this to calculate our daily sales information based on orders that've been completed (we don't count those that're waiting in our queue!)
    '''

    completed_count = len(completed_orders) #how many orders we've COMPLETED thus far
    total_revenue = 0

    for order in completed_orders:
        total_revenue += order.calculate_total() #I use existing method from our Order class to get total (in cents)

    average_order = 0

    if completed_count > 0: #this is so i prevent dividing by 0
        average_order = total_revenue / completed_count

    item_counts = {} #starting with empty dictionary where here I will keep count of how many times each item ordered

    for order in completed_orders:
        for item in order.items:
            name = item.name
            if name not in item_counts:
                item_counts[name] = 0
            item_counts[name] += 1

    most_popular = None #as i haven't found most popular item yet
    highest_count = 0

    for name in item_counts:
        count = item_counts[name] #getting number of times this item was ordered
        if count > highest_count:
            most_popular = name
            highest_count = count
        elif count == highest_count:
            if name < most_popular: #if both items have same count then i first go with whatever comes first (alphabetically)
                most_popular = name

    return {"completed_count": completed_count, "pending_count": pending_count, "total_revenue": total_revenue, "average_order": average_order, "most_popular": most_popular}
    #returning all calculated info together so we can use elsewhere in our cafe program
# 18/03/26: Coffee Corner - Coffee Ordering Program
from easygui import *

# A function that displays the menu for the customer
def display_menu():
    """
    Displays the coffee menu to the customer and returns a dictionary of available coffee options.
    
    Returns:
        dict: A dictionary containing coffee choices (1-5) as keys and dictionaries with coffee names
              and prices as values. Example: {'1': {'Espresso': 2.5}, '2': {'Americano': 3}, ...}
    """

# Menu displayed
    msgbox('''
Here's Our Coffee Menu:

[1] = Espresso - $2.50
[2] = Americano - $3.00
[3] = Latte - $4.00
[4] = Cappuccino - $3.50
[5] = Mocha - $4.50
''', title = 'Menu')

    # Values of the items in the menu
    coffee_menu = {
    '1':{'Espresso': 2.5},
    '2':{'Americano': 3},
    '3':{'Latte': 4},
    '4':{'Cappuccino': 3.5},
    '5':{'Mocha': 4.5},
    }

    return coffee_menu

# A function that receives the customer's name and order information
def take_order(coffee_menu):
    """
    Collects customer's name and coffee orders from the user with input validation.
    
    Args:
        coffee_menu (dict): Dictionary containing available coffee options and prices
        
    Returns:
        tuple: A tuple containing:
            - name (str): The customer's name (capitalized)
            - orders (list): A list of the customer's coffee choices (as strings like '1', '2', etc.)
    
    Validates:
        - Customer name: Must contain only letters (no numbers or special characters, spaces allowed)
        - Order amount: Must be between 1 and 5 coffees
        - Coffee choices: Must be valid menu numbers (1-5)
    """
    
    # Receiving customer's name input
    while True:
        name = enterbox('Hello there dear customer, what is your name?: ', title = 'Name').capitalize()
        
        # When the user has no entered anything
        if name is None:
            msgbox('Please enter a name', title = 'Error')
            
        # When the user has entered anything other character 
        elif name.strip() == '' or not name.replace(' ', '').isalpha():
            msgbox('Please enter only letters.', title = 'Error')

        else:
            break
        
    # Receiving the amount of orders (1 to 5 coffees per order only) input  
    while True:
        try:
            order_amount = integerbox('How many coffees will you be ordering? (Order limit is 5): ', lowerbound = 1, upperbound = 5, title = 'Amount')

            # When the user has not entered anything
            if order_amount is None:
                msgbox('Please enter a number from 1 to 5', title = 'Error')

            else:
                break
                
        # A safety net for when the customer has entered anything else but a number
        except:
            msgbox('Uh oh! You have not entered a number. Please try again.', title = 'Error')
        
    # Receiving coffee choices input
    orders = [] # Acts like an empty page for to write the customer's order on
    
    # Creates seperate boxes for the user to enter their order/s
    for i in range(order_amount):
        while True:
            display_menu()
            choice = enterbox(f"Enter choice #{i+1}: ", title = 'Choice')

            if choice is None:
                msgbox('Please enter a choice (The number/s that matches with your order/s)', title = 'Error')

            elif choice.strip() not in coffee_menu:
                msgbox('Invalid choice. Only enter number from 1 to 5.', title = 'Error')
                
            # The orders have been "noted down" (it's in the list) 
            else:
                orders.append(choice.strip())
                break     
              
    return name, orders 
              
# Calculating the total costs of the customer's order                   
def calculate_total(coffee_menu, orders):
    """
    Calculates the total cost of the customer's order.
    
    Args:
        coffee_menu (dict): Dictionary containing coffee options with their prices
        orders (list): List of customer's coffee choices (menu item numbers as strings)
        
    Returns:
        float: The total cost of all items in the order, rounded to 2 decimal places
    
    Process:
        - Iterates through each order selection
        - Looks up the price for each coffee choice in the menu
        - Sums all prices together
    """
    total = 0.0
    
    # Iterate through each coffee selection in the customer's order
    for selection in orders:
        # Get the coffee item dictionary for this selection from the menu
        item = coffee_menu[selection]

        # Extract the coffee name and price from the item dictionary
        for coffee_name, price in item.items():
            # Add the price to the running total
            total += price

    return total

# A function that contains all the other functions (putting together - like lego)
def main_program():
    """
    Main orchestration function that runs the complete coffee ordering workflow.
    
    This function:
        1. Displays a welcome message
        2. Shows the coffee menu
        3. Takes the customer's name and order
        4. Calculates the total cost
        5. Displays the receipt with order summary
        
    Returns:
        str: The customer's name (for use in the main loop)
    """

    welcome = msgbox('Welcome to the Coffee Corner!', title = 'Welcome')
    coffee_menu = display_menu()
    name, orders = take_order(coffee_menu)
    total = calculate_total(coffee_menu, orders)

    msgbox(f"Thank you {name} for your order!\nYour total is: ${total:.2f}\nEnjoy the rest of your day", title = 'Receipt')
    return name

# If the user wants to redo their order - change of mind
while True:
    name = main_program()
    repeat = buttonbox("In case you have changed your mind...Would you like to place another order?", choices = ["Yes", "No"], title = 'Confirm')

    # Customer has chosen "No"
    if repeat != "Yes":
        msgbox(f"Have a lovely day {name}! See you next time.", title = 'Goodbye')
        break

    # Customer has chosen "Yes"
    else:
        msgbox(f'Order canceled. No worries! We shall re-take your order', title = 'Retake')
    
    

            

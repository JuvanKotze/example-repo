
# ========The beginning of the class==========
class Shoe:
    """Represents a shoe with country, code, product, cost and quantity."""

    # Initialising instance variables
    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    def get_cost(self):
        """Returns the cost of the shoe."""
        return self.cost

    def get_quantity(self):
        """Returns the quantity of the shoe."""
        return self.quantity

    # Creating __str__ method to return shoe object string
    def __str__(self):
        """Returns a string representation of the shoe"""
        return (
            f"Country: {self.country},"
            f"Code: {self.code},"
            f"Product: {self.product},"
            f"Cost: {self.cost},"
            f"Quantity: {self.quantity}"
            )


# =============Shoe list===========

shoe_list = []

# ==========Functions outside the class==============


# Defining function that reads shoe data from inventory.txt file
def read_shoes_data():
    """Read shoe data from inventory.txt and append Shoe object to shoe_list"""
    # Using try and except to ensure program doesn't crash
    try:
        with open("inventory.txt", "r") as file:
            next(file)  # Skipping header
            for lines in file:
                temp = lines.strip()
                temp = temp.split(",")

                # Creating and appending each shoe object to shoe_list
                shoe = Shoe(
                    temp[0].strip(),
                    temp[1].strip(),
                    temp[2].strip(),
                    float(temp[3].strip()),
                    int(temp[4].strip())
                )
                shoe_list.append(shoe)

    # File not found error
    except FileNotFoundError:
        print("Error: inventory.txt not found")

    # Invalid data format error
    except ValueError:
        print("Error: Data format in file is invalid")

    # Any other unexpected errors
    except Exception as err:
        print(f"Unexpected error: {err}")


# Defining function which allows staff to input new shoes
def capture_shoes():
    """Prompting user to enter shoe details and append new Shoe to shoe_list"""
    # Using try and except to ensure program doesn't crash
    try:
        # Requesting user input
        country = input("Enter country:")
        code = input("Enter code:")
        product = input("Enter shoe name:")
        cost = float(input("Input shoe price:"))
        quantity = int(input("Enter shoe quantity:"))

        # Creating shoe object
        shoe = Shoe(country, code, product, cost, quantity)

        # Appending new shoe object to shoe_list
        shoe_list.append(shoe)

        # Writing new shoe to inventory.txt so data isn't lost
        with open("inventory.txt", "a") as file:
            file.write(
                f"\n{shoe.country},"
                f"{shoe.code},"
                f"{shoe.product},"
                f"{shoe.cost},"
                f"{shoe.quantity}"
            )
        print(f"{product} has been added.")

    # Invalid data format error
    except ValueError:
        print("Error: Cost must be a number and quantity a whole number.")

    # Any other unexpected errors
    except Exception as err:
        print(f"Unexpected Error: {err}")


# Defining function to see all shoe objects
def view_all():
    """Prints all shoes in shoe_list"""
    # Case where there are 0 shoes in shoe_list, print no shoes are found
    if len(shoe_list) == 0:
        print("No shoes found")

    # Printing all shoe objects in shoe_list
    else:
        for shoe in shoe_list:
            print(shoe)


# Function to see which shoe has lowest stock, giving user option to restock
def re_stock():
    """Finds lowest stock shoe and prompts user to restock or not"""
    # Using try and except to ensure program doesn't crash
    try:
        # Case where there are 0 shoes in shoe_list, print no shoes are found
        if len(shoe_list) == 0:
            print("No shoes found")
            return

        # Determining the shoe with the lowest stock quantity
        lowest_shoe = min(shoe_list, key=lambda shoe: shoe.get_quantity())
        print(f"Lowest stock shoe: {lowest_shoe}")

        # Prompting user whether they'd like to restock or not
        restock_option = input("Restock this shoe (Enter Yes or No):").lower()
        print("-----------------------------------")

        if restock_option == "yes":
            # Prompting user to enter how much stock to add
            quantity_to_add = int(input("How much stock to add:"))
            print("-----------------------------------")
            # Adding desired stock amount to the current quantity
            lowest_shoe.quantity += quantity_to_add
            print(f"New quantity: {lowest_shoe.quantity}")

            with open("inventory.txt", "r") as file:
                lines = file.readlines()

            with open("inventory.txt", "w") as file:
                # Looping through lines in file
                for line in lines:
                    temp = line.strip().split(",")
                    # Adding the new stock amount to the inventory.txt file
                    if temp[2] == lowest_shoe.product:
                        file.write(
                                   f"{lowest_shoe.country},"
                                   f"{lowest_shoe.code},"
                                   f"{lowest_shoe.product},"
                                   f"{lowest_shoe.cost},"
                                   f"{lowest_shoe.quantity}\n"
                                )
                    # Leaving line as is
                    else:
                        file.write(line)

            # Confirming update
            print("File updated")
        # Confirming that restock isn't happening
        else:
            print("Restock Terminated")

    # Invalid data format error
    except ValueError:
        print("Please enter a whole number for quantity")

    # File not found error
    except FileNotFoundError:
        print("Error: inventory.txt not found")

    # Any other unexpected errors
    except Exception as err:
        print(f"Unexpected Error: {err}")


# Defining function to search for a shoe by its shoe code
def search_shoe():
    """Searches for a shoe by code and prints it if found"""
    # Using try and except to ensure program doesn't crash
    try:
        # Prompting user to enter shoe code for shoe needing to be searched
        code_to_search = input("Please enter shoe code:")

        # Loop to find shoe.code that matches code_to_search entered by user
        for shoe in shoe_list:
            if shoe.code == code_to_search:
                print(shoe)
                return

        # Printing shoe not found if there is no match
        print("Shoe not found")

    # Any other unexpected errors
    except Exception as err:
        print(f"Unexpected Error: {err}")


# Defining function that calculates the stock value per item
def value_per_item():
    """Calculates and prints total stock value for each shoe"""
    # Using try and except to ensure program doesn't crash
    try:
        # Loop through shoe list and multiply each shoe's cost with quantity
        for shoe in shoe_list:
            stock_value_per_shoe = shoe.cost * shoe.quantity
            print(f"{shoe.product}'s value is: {stock_value_per_shoe}")

    # Any other unexpected errors
    except Exception as err:
        print(f"Unexpected Error: {err}")


# Defining function to find the shoe with highest quantity
def highest_qty():
    """Finds and prints the shoe with the highest quantity"""
    # Using try and except to ensure program doesn't crash
    try:
        # In case where there might be zero shoes in shoe_list, print not found
        if len(shoe_list) == 0:
            print("No shoes found")
            return

        # Determining shoe with the highest stock quantity
        highest_quantity_shoe = max(
            shoe_list,
            key=lambda shoe: shoe.get_quantity())
        print(f"For Sale: {highest_quantity_shoe}")

    # Any other unexpected errors
    except Exception as err:
        print(f"Unexpected Error: {err}")


# ==========Main Menu=============
'''
Create a menu that executes each function above.
This menu should be inside the while loop. Be creative!
'''
# appending all shoes to the shoe_list
read_shoes_data()

# Creating while loop to continue menu till 0 is entered to end
while True:
    print("-----------------------------------")
    print("Menu (Please enter the number of the menu item, for example, 1):")
    print("-----------------------------------")
    print(
        "1. Add a Shoe"
        "\n2. View All shoes"
        "\n3. Restock shoe with lowest stock"
        "\n4. Search for a specific shoe"
        "\n5. See value per shoe (stock * price)"
        "\n6. See highest stock shoe (For Sale)"
        "\n0. Quit Program"
          )

    # Requesting the user's choice
    print("-----------------------------------")
    user_choice = input("Please select desired menu item:")
    print("-----------------------------------")

    # Calling defined functions
    if user_choice == "1":
        capture_shoes()
        print("-----------------------------------")
    elif user_choice == "2":
        view_all()
        print("-----------------------------------")
    elif user_choice == "3":
        re_stock()
        print("-----------------------------------")
    elif user_choice == "4":
        search_shoe()
        print("-----------------------------------")
    elif user_choice == "5":
        value_per_item()
        print("-----------------------------------")
    elif user_choice == "6":
        highest_qty()
        print("-----------------------------------")
    elif user_choice == "0":
        print("Program Ended")
        print("-----------------------------------")
        break
    else:
        print("Invalid input, try again:")
        print("-----------------------------------")

'''
Reference List:
GeeksforGeeks. (2025). Python Docstrings.
https://www.geeksforgeeks.org/python/python-docstrings/


GeeksforGeeks. (2025). Python min() Function.
https://www.geeksforgeeks.org/python/python-min-function/


GeeksforGeeks. (2026). Python Exception Handling.
https://www.geeksforgeeks.org/python/python-exception-handling/


Python. (n.d.). 8. Errors and Exceptions.
https://docs.python.org/3/tutorial/errors.html


Python. (n.d.). Built-in Exceptions.
https://docs.python.org/3/library/exceptions.html


Python. (n.d.). Sorting Techniques.
https://docs.python.org/3/howto/sorting.html#key-functions


W3Schools. (n.d.). Python Lambda.
https://www.w3schools.com/python/python_lambda.asp


Reddit. (2024). Trying to skip the first line of a CSV file by using row[1:].
It only works after I already write "for row in reader: but don't know why.
https://www.reddit.com/r/learnpython/comments/1bopgxj/trying_to_skip_the_first_line_of_a_csv_file_by/
'''

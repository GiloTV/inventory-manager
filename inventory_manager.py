# Command-line inventory manager

def show_inventory():
    for item, total_items in inventory.items():
        print(f"Item: {item} total: {total_items}")


def add_new_item():
    item = input("New item name: ")
    item = item.strip().lower()

    if item in inventory:
        print(f"{item} already exists in inventory")

    else:
        quantity = input("How much is in stock? ")
        quantity = quantity.strip()
        if item and quantity.isdigit():
            quantity = int(quantity)
            inventory[item] = quantity
        elif item:
            print(f"Incorrect quantity provided {quantity} is not a number. Added product to stock but set quantity to 0")
            quantity = 0
            inventory[item] = quantity
        else:
            print('No new item provided')

def remove_item_from_inventory():   
    show_inventory()
    item = input("What item would you like to delete")
    item = item.strip().lower()
    delete_flag = input(f"To delete {item} type 'yes' or 'y'")
    if item in inventory and (delete_flag == 'yes' or delete_flag == 'y') :
        inventory.pop(item)
        print(f"{item} was removed successfully")
    else:
        print(f"Remove cancelled")

def search_item():
    while True:
        item = input("What item are you looking for? | Type 'back' or 'b' to return to previous menu \n")
        item = item.strip().lower()
        if item in inventory:
            print(f"{item} found in the system, stock: {inventory[item]}")
        elif item == 'back' or item == 'b':
            print("Back to main menu")
            break       
        else:
            print(f"There is no item called '{item}' in inventory")

def update_item_stock():
    item = input("What item would you like to update")
    item = item.strip().lower()
    if item in inventory:
        print(f"{item} found in the system, stock: {inventory[item]}")
        stock = input("Insert the new stock of selected item: ")
        stock = stock.strip()
        if stock.isdigit():
            stock = int(stock)
            inventory[item] = stock
        else:
            print("The stock provided is not a number")
    else:
        print(f"There is no item called '{item}' in inventory try again")

inventory = {
    "keyboard": 10,
    "mouse": 15,
    "monitor": 5
}
opt = ""

# Inventory manager menu option selector
while True:
    opt = input(f"""
    {'*' * 30}
    1. Show inventory
    2. Add item
    3. Remove item
    4. Search item
    5. Update quantity
    6. Exit
    {'*' * 30}
    Option: """)

    match opt:
        case '1':
            print("Show inventory option selected:")
            show_inventory()
        case '2':
            print("Add item option selected: ")
            add_new_item() 
        case '3': 
            print("Remove item from inventory selected")
            remove_item_from_inventory()
        case '4':
            print("Search item selected")
            search_item()
        case '5':
            print("Update quantity")
            update_item_stock()
        case '6':
            print('Option number 6, Goodbye')
            break
        case _:
            print('Invalid option, try again')    





inventory = {
    "apple": {"price": 0.50, "stock": 20},
    "bread": {"price": 2.00, "stock": 5},
    "milk": {"price": 1.20, "stock": 10},
    "eggs": {"price": 3.00, "stock": 8}
            }

cart = {}

def view_inventory(inventory):
    print("---------------------------- INVENTORY -------------------------------------")
    for item in inventory:
        print(f"{item} - ${inventory[item]['price']} ({inventory[item]['stock']} in stock).")

def view_cart(inventory, cart):
    print("----------------------------------YOUR SHOPPING CART---------------------------------------------------------------------")
    item_to_get = 0
    item_total = 0
    grand_total = 0
    if not cart:
        print("Cart is Empty")
    for item_to_get in cart:
        item_total = inventory[item_to_get]['price'] * cart[item_to_get]
        grand_total += item_total
        print(f"Item- {item_to_get} Number - {cart[item_to_get]} Price - ${inventory[item_to_get]['price']} Item Total - {item_total:.2f} Grand Total - {grand_total:.2f}")

def add_to_cart(inventory, cart):
   while True:
        item_to_get: str = input("What item do you want to get? (Press q to exit): ")
        item_to_get = item_to_get.lower()
        if item_to_get == 'q':
            view_inventory(inventory)
            view_cart(inventory, cart)
            break
        elif not item_to_get:
            print("Please enter a value: ")
            continue
        elif item_to_get not in inventory:
            print("Item is not in inventory")
            continue

        try:
            item_quantity = int(input("How many do you want?: "))
            if item_quantity <= inventory[item_to_get]['stock']:
                if item_to_get in cart:
                    cart[item_to_get] += item_quantity
                else:
                    cart[item_to_get] = item_quantity
                inventory[item_to_get]['stock'] -= item_quantity
            else:
                print(f"There are only {inventory[item_to_get]['stock']} {item_to_get} left in stock.")
            view_inventory(inventory)
            view_cart(inventory, cart)
        except ValueError:
            print("Not a valid integer")

def remove_from_cart(inventory, cart):
   while True:
        item_to_remove: str = input("What item do you want to remove? (Press q to exit): ")
        item_to_remove = item_to_remove.lower()
        if item_to_remove == 'q':
            view_inventory(inventory)
            view_cart(inventory, cart)
            break
        elif not item_to_remove:
            print("Please select an item: ")
            continue
        elif item_to_remove not in cart:
            print("Item is not in cart")
            continue

        try:
            item_quantity = int(input("How many do you want to remove?: "))
            if cart[item_to_remove] >= item_quantity:
               cart[item_to_remove] -= item_quantity
               inventory[item_to_remove]['stock'] += item_quantity
            else:
                print(f"There are only {cart[item_to_remove]} {item_to_remove} in cart.")
                continue
            view_inventory(inventory)
            view_cart(inventory, cart)
        except ValueError:
            print("Not a valid integer")

while True:
        print(""" 1. View inventory
                  2. View cart
                  3. Add to cart
                  4. Remove from cart
                  5. Checkout
                  6. Quit
                  """)
        try:
            user_input = int(input("Choose any of the displayed numbers to perform their corresponding action: "))
            if user_input == 1:
                view_inventory(inventory)
            elif user_input == 2:
                view_cart(inventory, cart)
            elif user_input == 3:
                add_to_cart(inventory, cart)
            elif user_input == 4:
                remove_from_cart(inventory, cart)
            elif user_input == 5:
                view_cart(inventory, cart)
                cart.clear()
                continue
            elif user_input == 6:
                cart.clear()
                break
            else:
                print("Invalid input")
                continue
        except ValueError:
            print("Input must be an integer")
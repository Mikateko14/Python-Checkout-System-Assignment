def add_to_cart(cart):
    """Handles adding items and updating quantities."""
    item_name = input("Enter the item name: ")

    # Input validation for price and quantity
    try:
        price = float(input(f"Enter the price of {item_name}: R"))
        quantity = int(input(f"Enter the quantity of {item_name}: "))

        if item_name in cart:
            # Update quantity if item exists [cite: 21]
            cart[item_name]["quantity"] += quantity
            # We assume the price stays the same as the initial entry
        else:
            # Add new item to dictionary [cite: 10, 11]
            cart[item_name] = {"price": price, "quantity": quantity}

        print(f"{quantity} x {item_name}(s) added to the cart.")
    except ValueError:
        print("Invalid input. Please enter numeric values for price and quantity.")


def view_cart(cart):
    """Displays the current contents and individual totals[cite: 22]."""
    if not cart:
        print("\nYour cart is empty.")
        return 0

    print("\nYour Shopping Cart:")
    total_cart_value = 0

    for item, details in cart.items():
        # Calculate total for each item [cite: 22]
        item_total = details["price"] * details["quantity"]
        total_cart_value += item_total
        # Use F-strings for formatting
        print(f"{item}: {details['quantity']} @ R{details['price']:.2f} each. Total: R{item_total:.2f}")

    print(f"Total Cart Value: R{total_cart_value:.2f}")[cite: 23, 80]
    return total_cart_value


def main():
    shopping_cart = {}  # Dictionary collection [cite: 10, 38]

    # Looping construct for the menu [cite: 36]
    while True:
        print("\n1. Add Item to Cart")
        print("2. View Cart")
        print("3. Checkout")
        print("4. Exit")

        choice = input("Enter your choice: ")

        # Decision constructs to handle menu selection [cite: 34]
        if choice == '1':
            add_to_cart(shopping_cart)
        elif choice == '2':
            view_cart(shopping_cart)
        elif choice == '3':
            total = view_cart(shopping_cart)
            if total > 0:
                print("Thank you for shopping with us! Proceeding to checkout...")[cite: 87]
                break
        elif choice == '4':
            print("Exiting program. Goodbye!")[cite: 24]
            break
        else:
            print("Invalid choice. Please select 1-4.")


# Run the program
if __name__ == "__main__":
    main()
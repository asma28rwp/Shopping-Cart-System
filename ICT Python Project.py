items = []
prices = []
quantities = []
def add_item():
    print("---Add Item---")
    while True:
        name=input("Enter item name: ").strip()
        if name:
            break
        print("Error: Item name cannot be empty!")

    while True:
        price=input("Enter item price: Rs ")
        if price.replace('.', '', 1).isdigit():
            price=float(price)
            if price>0:
                break
            print("Error: Price must be greater than 0!")
        else:
            print("Error: Please enter a valid price!")

    while True:
        quantity=input("Enter quantity: ")
        if quantity.isdigit():
            quantity=int(quantity)
            if quantity>0:
                break
            print("Error: Quantity must be greater than 0!")
        else:
            print("Error: Please enter a valid quantity!")
    
    items.append(name)
    prices.append(price)
    quantities.append(quantity)
    print(name,"x",quantity,"added to cart!")

def remove_item():
    if len(items)==0:
        print("Your Cart is empty!")
        return
    print("\n---Remove Item---")
    view_cart()
    
    while True:
        choice=input("Enter item number to remove: ")
        if choice.isdigit():
            index=int(choice)-1
            if index>=0 and index<len(items):
                break
            print("Error: Please enter a number between 1 and",len(items))
        else:
            print("Error: Please enter a valid number!")
    
    removed_item = items[index]
    items.pop(index)
    prices.pop(index)
    quantities.pop(index)
    print(removed_item,"removed from cart!")

def view_cart():
    if len(items) == 0:
        print("Your Cart is empty!")
        return
    
    print("\n---Shopping Cart---")
    print("No.  Item        Price      Qty     Subtotal")
    print("----------------------------------------------")
    for i in range(len(items)):
        subtotal=prices[i]*quantities[i]
        print(f"{i+1:<5} {items[i]:<10} Rs{prices[i]:<9.2f} {quantities[i]:<6} Rs{subtotal:.2f}")

def calculate_total():
    if len(items)==0:
        print("Your Cart is empty!")
        return
    
    total=0
    for i in range(len(items)):
        total+=prices[i]*quantities[i]
    
    print("\n--- Total Cost ---")
    view_cart()
    print(f"\nTOTAL = Rs{total:.2f}")

def update_quantity():
    if len(items)==0:
        print(" Your Cart is empty!")
        return
    print("\n---Update Quantity---")
    view_cart()
    
    while True:
        choice=input("Enter item number to update:")
        if choice.isdigit():
            index=int(choice)-1
            if index>=0 and index<len(items):
                break
            print("Error: Please enter a number between 1 and",len(items))
        else:
            print("Error: Please enter a valid number!")
    
    while True:
        newQuantity=input("Enter new quantity for "+items[index]+":")
        if newQuantity.isdigit():
            quantities[index]=int(newQuantity)
            break
        print("Error: Please enter a valid quantity!")
    
    print("Quantity updated for",items[index])

def search_item():
    if len(items)==0:
        print("Cart is empty!")
        return
    
    print("\n--- Search Item ---")
    search_term=input("Enter item name to search: ").lower().strip()
    
    if not search_term:
        print("Error: Search term cannot be empty!")
        return
    
    found=False
    for i in range(len(items)):
        if search_term in items[i].lower():
            if not found:
                print("\nSearch Results:")
                found=True
            subtotal = prices[i] * quantities[i]
            print(f"{i+1}. {items[i]} - Rs{prices[i]:.2f} x{quantities[i]} = Rs{subtotal:.2f}")
    
    if not found:
        print("No items found matching your search.")

def clear_cart():
    if len(items)==0:
        print("Cart is already empty!")
        return
    
    confirm = input("Are you sure you want to clear the cart? (yes/no): ").lower().strip()
    if confirm=="yes":
        items.clear()
        prices.clear()
        quantities.clear()
        print("Cart Cleared Successfully!")
    else:
        print("Clear Cancelled!")

def show_menu():
    print("\n======SHOPPING CART SYSTEM======")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. View Cart")
    print("4. Calculate Total")
    print("5. Update Quantity")
    print("6. Search Item")
    print("7. Clear Cart")
print("8. Exit")

def main():
    print("Welcome to the Shopping Cart System!")
    while True:
        show_menu()
        
        while True:
            choice=input("Enter your choice (1-8): ").strip()
            if choice.isdigit():
                choice=int(choice)
                if 1 <=choice<=8:
                    break
            print("Invalid choice! Please enter a number between 1-8")
        
        if choice==1:
            add_item()
        elif choice==2:
            remove_item()
        elif choice==3:
            view_cart()
        elif choice==4:
            calculate_total()
        elif choice==5:
            update_quantity()
        elif choice==6:
            search_item()
        elif choice==7:
            clear_cart()
        elif choice==8:
            print("\nThank you for shopping! Goodbye!")
            break

main()
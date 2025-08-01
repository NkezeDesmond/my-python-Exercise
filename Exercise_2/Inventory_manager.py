def format_currency(value):
    return f"dola{value:,}"
def add_item(inventory):
    name= input("Enter item name:").strip()
    if name in inventory:
        print(f"{name}  already exists in inventory.")
        return
    try:
        price = float(input("Enter price:"))
        stock = int(input("Enter stock quality:"))
        category = input(input("Enter Category:"))
        inventory[name] = {
            "price": price,
            "Stock": stock,
            "category":category,
        }
        print(f"{name} added successfully.")
    except ValueError:
        print("Invalid input. please enter the numeric value for a price and stock.")
def Update_stock(inventory):
    name = input("Enter item name to update stock:").strip()
    if name not in inventory:
        print("item not found.")
        return
    try:
        change = int(input("Enter Quantity to add/remove (use negative number to remove):"))
        inventory[name]["stock"] += change
        if inventory[name]["stock"] <=0
        inventory[name]["stock"]=0
        print(f"{name} stock updated. Current stock: {inventory[name] ['stock']}")
    except ValueError:
        print("Invalid input. Enter an integer value.")
def search_by_category(inventory):
    category = input("Category to search:").strip()
    found_items=[
        (name, details) for name, details in inventory.items()
        if details["category"].lower() == category.lower()
    ]
    if not found_items:
        print(f"No items found in category '{category}'.")
        return
    print(f"{name} -{format_currency(details['price'])} ({details['stock']} in stock)")
def check_low_stock(inventory):
    low_items = [
        (name, item["stock"]) for name, item in inventory.items()
        if item["stock"] <= 5
    ]
    if not low_items:
        print("good NO Low-stock items.")
        return
    print("\n LOW STOCK ALERT:")
    for name, stock in low_items:
        print(f"- {name} ({stock} units remaining)")
def  show_menu(inventory):
        while True:
            print("\n== SMART INVENTORY MANAGER ===")
            calculate_inventory_value(inventory)
            check_low_stock(inventory)
            
            print("\nMenu Options:")
            print("1. Add New item")
            print("2. Update Stock")
            print("3. Search items by Category")
            print("4. Check Low Stock Items")
            print("5. Calculate Total Inventory Value")
            print("6. Exit")
            
            choice = input("Choose option: ")
            if choice == "1":
                add_item(inventory)
            elif choice == "2":
                update_stock(inventory)
            elif choice == "3":
                search_by_category(inventory)
            elif choice == "4":
                check_low_stock(inventory)
            elif choice == "5":
                calculate_inventory_value(inventory)
            elif choice == "6":
                print("Exiting Inventory Manager. GoodBye Sir Desmond!")
                break
            else:
                print("Invalid option. please select a valid number (1-6).")
def main():
    inventory = [
        "laptop": {"price": 25000.88, "stock": 2, "category": "Electronics"},
        "phone": {"price": 300000.00, "stock": 20, "category": "Electronics"},
        "Mouse": {"price": 2500.00, "stock": 30, "category": "Accessories":},
        "Notebook": {"price": 200000.00, "stock": 13, "category": "Stationery"}
    ]
    show_menu(inventory)
if __name__ == "__main__":
    
        
        
    pass
        
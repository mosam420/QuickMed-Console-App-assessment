#!/usr/bin/env python3
"""
MediTrack - Simple console pharmacy inventory & sales app
Assessment: Medicine Sale Entry, Inventory View & Update
In-memory storage only. Clean modular functions, basic error handling.
"""

from datetime import datetime

# In-memory storage
medicines = {
    # sample initial inventory
    "paracetamol": {"price": 25.0, "stock": 100},
    "amoxicillin": {"price": 45.0, "stock": 50},
    "cetirizine": {"price": 30.0, "stock": 75},
}
sales = []  # list of sale entries


def display_menu():
    print("\n=== MediTrack Pharmacy Console ===")
    print("1. View inventory")
    print("2. Add new medicine")
    print("3. Update medicine (price/stock)")
    print("4. Process a sale")
    print("5. View sales history")
    print("6. Exit")


def view_inventory():
    if not medicines:
        print("\nInventory is empty.")
        return
    print("\nCurrent Inventory:")
    print(f"{'Medicine':20} {'Price':>8} {'Stock':>8}")
    print("-" * 38)
    for name, info in sorted(medicines.items()):
        print(f"{name:20} {info['price']:8.2f} {info['stock']:8d}")
    print("-" * 38)


def add_new_medicine():
    name = input("Enter medicine name to add: ").strip().lower()
    if not name:
        print("Medicine name cannot be empty.")
        return
    try:
        price = float(input("Enter unit price: ").strip())
        qty = int(input("Enter initial stock quantity: ").strip())
        if price < 0 or qty < 0:
            print("Price and quantity must be non-negative.")
            return
    except ValueError:
        print("Invalid number entered. Operation cancelled.")
        return

    if name in medicines:
        print(f"{name} already exists. Use update option to change price/stock.")
        return

    medicines[name] = {"price": price, "stock": qty}
    print(f"Added '{name}' with price {price:.2f} and stock {qty}.")


def update_medicine():
    name = input("Enter medicine name to update: ").strip().lower()
    if name not in medicines:
        print(f"{name} not found in inventory.")
        return
    info = medicines[name]
    print(f"Current - Price: {info['price']:.2f}, Stock: {info['stock']}")
    try:
        choice = input("Update (p)rice, (s)tock, or (b)oth? [p/s/b]: ").strip().lower()
        if choice == "p" or choice == "b":
            new_price = float(input("Enter new price: ").strip())
            if new_price < 0:
                print("Price must be non-negative.")
                return
            info["price"] = new_price
        if choice == "s" or choice == "b":
            delta = input("Enter quantity to add (use negative to reduce): ").strip()
            delta_int = int(delta)
            new_stock = info["stock"] + delta_int
            if new_stock < 0:
                print("Stock cannot go negative.")
                return
            info["stock"] = new_stock
        medicines[name] = info
        print(f"Updated {name}. Now price: {info['price']:.2f}, stock: {info['stock']}")
    except ValueError:
        print("Invalid input. Update cancelled.")


def find_medicine(name_input):
    """Return canonical name if exists (case-insensitive match), else None."""
    name_input = name_input.strip().lower()
    if name_input in medicines:
        return name_input
    # try fuzzy simple match: startswith
    for name in medicines:
        if name.startswith(name_input):
            return name
    return None


def process_sale():
    customer = input("Customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    med_in = input("Medicine name: ").strip().lower()
    med_key = find_medicine(med_in)
    if not med_key:
        print("Medicine not found in inventory.")
        return

    try:
        qty = int(input("Quantity purchased: ").strip())
        if qty <= 0:
            print("Quantity must be positive.")
            return
    except ValueError:
        print("Invalid quantity entered.")
        return

    med = medicines[med_key]
    if qty > med["stock"]:
        print(f"Insufficient stock. Available: {med['stock']}")
        return

    # compute total
    unit_price = med["price"]
    total = unit_price * qty

    # confirm sale
    confirm = input(f"Confirm sale of {qty} x {med_key} to {customer} for {total:.2f}? (y/n): ").strip().lower()
    if confirm != "y":
        print("Sale cancelled.")
        return

    # reduce stock and record sale
    med["stock"] -= qty
    sale_record = {
        "customer": customer,
        "medicine": med_key,
        "quantity": qty,
        "unit_price": unit_price,
        "total": total,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    sales.append(sale_record)

    print_bill(sale_record)


def print_bill(sale):
    print("\n" + "=" * 40)
    print(" " * 10 + "QuickMed Pharmacy")
    print(" " * 7 + "Sales Receipt / Bill")
    print("=" * 40)
    print(f"Date: {sale['date']}")
    print(f"Customer: {sale['customer']}")
    print("-" * 40)
    print(f"{'Medicine':20}{'Qty':>5}{'Price':>8}{'Line Total':>10}")
    print("-" * 40)
    print(f"{sale['medicine']:20}{sale['quantity']:5d}{sale['unit_price']:8.2f}{sale['total']:10.2f}")
    print("-" * 40)
    print(f"{'Total payable:':>33} {sale['total']:7.2f}")
    print("=" * 40)


def view_sales_history():
    if not sales:
        print("\nNo sales recorded yet.")
        return
    print("\nSales History:")
    print(f"{'Date':20} {'Customer':15} {'Medicine':15} {'Qty':>4} {'Total':>8}")
    print("-" * 70)
    for s in sales:
        date_short = s["date"]
        print(f"{date_short:20} {s['customer'][:15]:15} {s['medicine'][:15]:15} {s['quantity']:4d} {s['total']:8.2f}")
    print("-" * 70)


def main():
    while True:
        display_menu()
        choice = input("Select an option [1-6]: ").strip()
        try:
            if choice == "1":
                view_inventory()
            elif choice == "2":
                add_new_medicine()
            elif choice == "3":
                update_medicine()
            elif choice == "4":
                process_sale()
            elif choice == "5":
                view_sales_history()
            elif choice == "6":
                print("Exiting MediTrack. Goodbye!")
                break
            else:
                print("Invalid option. Please choose 1-6.")
        except Exception as e:
            # generic catch to avoid crash; in a real app we'd log this
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()

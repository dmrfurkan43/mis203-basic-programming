
products = {
    "P001": {"name": "Bicycle Helmet", "price": 850, "stock": 10},
    "P002": {"name": "Bike Lock", "price": 350, "stock": 15},
    "P003": {"name": "Bike Pump", "price": 500, "stock": 8}
}


def show_stock():
    print("CURRENT STOCK")

    for code in products:
        print("Product Code:", code)
        print("Name:", products[code]["name"])
        print("Price:", products[code]["price"])
        print("Stock:", products[code]["stock"])
        print("----------------")


def sell_item():
    code = input("Enter product code: ")

    if code in products:
        quantity = int(input("Enter quantity: "))

        if quantity > 0 and quantity <= products[code]["stock"]:
            products[code]["stock"] = products[code]["stock"] - quantity
            print("Sale successful!")

        else:
            print("Not enough stock or invalid quantity!")

    else:
        print("Product not found!")


def restock_item():
    code = input("Enter product code: ")

    if code in products:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            products[code]["stock"] = products[code]["stock"] + quantity
            print("Stock updated!")

        else:
            print("Invalid quantity!")

    else:
        print("Product not found!")


def print_report():
    total_stock = 0
    total_value = 0

    print("INVENTORY REPORT")

    for code in products:
        print("Product:", products[code]["name"])
        print("Stock:", products[code]["stock"])

        total_stock = total_stock + products[code]["stock"]
        total_value = total_value + (products[code]["price"] * products[code]["stock"])

    print("Total Stock:", total_stock)
    print("Total Inventory Value:", total_value)


while True:
    print("INVENTORY DESK")
    print("1. Show Stock")
    print("2. Sell Item")
    print("3. Restock Item")
    print("4. Print Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_stock()

    elif choice == "2":
        sell_item()

    elif choice == "3":
        restock_item()

    elif choice == "4":
        print_report()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")

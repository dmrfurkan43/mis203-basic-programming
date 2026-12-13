from cafe import CATEGORIES, Order
from storage import (
    append_order,
    load_menu,
    load_orders,
    save_menu,
    write_report,
)


def show_menu(menu):
    for item in menu.values():
        print(item)


def take_order(menu):
    customer = input("Customer name: ").strip()

    if customer == "":
        print("Customer name cannot be empty.")
        return

    orders = load_orders()
    order_id = len(orders) + 1

    order = Order(order_id, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()

        if code == "DONE":
            break

        if code not in menu:
            print("Unknown code.")
            continue

        item = menu[code]

        try:
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        if order.add(item, quantity):
            print(f"Added: {quantity} x {item.name}")
        else:
            print(f"Not enough stock. Available: {item.stock}")

    if len(order.lines) == 0:
        print("Order cancelled (no items).")
        return

    print(order.receipt())

    append_order(order)
    save_menu(menu)


def show_history():
    orders = load_orders()

    if len(orders) == 0:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        item_count = sum(items.values())

        print(
            f"{order_id} | {customer} | "
            f"{item_count} items | {total:.2f} TRY"
        )


def show_report(menu):
    orders = load_orders()

    total_revenue = 0
    sold_items = {}
    category_sales = {category: 0 for category in CATEGORIES}

    for order_id, customer, items, total in orders:
        total_revenue = total_revenue + total

        for code, quantity in items.items():
            if code not in sold_items:
                sold_items[code] = 0

            sold_items[code] = sold_items[code] + quantity

            if code in menu:
                category = menu[code].category
                category_sales[category] = (
                    category_sales[category] + quantity
                )

    order_count = len(orders)

    if order_count > 0:
        average_order = total_revenue / order_count
    else:
        average_order = 0

    if len(sold_items) > 0:
        best_seller_code = max(sold_items, key=sold_items.get)
        best_seller_quantity = sold_items[best_seller_code]

        if best_seller_code in menu:
            best_seller_name = menu[best_seller_code].name
        else:
            best_seller_name = best_seller_code

        best_seller = (
            f"{best_seller_name} ({best_seller_quantity})"
        )
    else:
        best_seller = "none"

    low_stock = []

    for item in menu.values():
        if item.stock < 5:
            low_stock.append(f"{item.name} ({item.stock})")

    if len(low_stock) > 0:
        low_stock_text = ", ".join(low_stock)
    else:
        low_stock_text = "none"

    report_lines = [
        f"Orders: {order_count}",
        f"Revenue: {total_revenue:.2f} TRY",
        f"Average order: {average_order:.2f} TRY",
        f"Best seller: {best_seller}",
        "Items sold by category:",
    ]

    for category, quantity in category_sales.items():
        report_lines.append(f"  {category}: {quantity}")

    report_lines.append(f"Low stock: {low_stock_text}")

    for line in report_lines:
        print(line)

    write_report(report_lines)

    print("Report saved to data/report.txt")


def main():
    try:
        menu = load_menu()
    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return

    print(
        f"Campus Cafe Order Desk - {len(menu)} items loaded"
    )

    while True:
        command = input(
            "menu / order / history / report / quit: "
        ).strip().lower()

        if command == "menu":
            show_menu(menu)

        elif command == "order":
            take_order(menu)

        elif command == "history":
            show_history()

        elif command == "report":
            show_report(menu)

        elif command == "quit":
            print("Goodbye.")
            break

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
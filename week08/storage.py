from pathlib import Path

from cafe import CATEGORIES, MenuItem

DATA = Path(__file__).resolve().parent / "data"

MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}

    with open(MENU_FILE, "r", encoding="utf-8") as file:
        line_number = 0

        for line in file:
            line_number = line_number + 1
            line = line.strip()

            parts = line.split("|")

            if len(parts) != 5:
                print(f"Skipped line {line_number}: {line}")
                continue

            code = parts[0].upper()
            name = parts[1]
            category = parts[2]
            
            try:
                price = float(parts[3])
                stock = int(parts[4])
            except ValueError:
                print(f"Skipped line {line_number}: {line}")
                continue

            if category not in CATEGORIES:
                print(f"Skipped line {line_number}: {line}")
                continue

            item = MenuItem(code, name, category, price, stock)
            menu[code] = item

    return menu


def save_menu(menu):
    menu_text = ""

    for item in menu.values():
        menu_text = menu_text + item.to_line() + "\n"

    with open(MENU_FILE, "w", encoding="utf-8") as file:
        file.write(menu_text)


def append_order(order):
    with open(ORDERS_FILE, "a", encoding="utf-8") as file:
        file.write(order.to_line() + "\n")


def load_orders():
    orders = []

    if not ORDERS_FILE.exists():
        return orders

    with open(ORDERS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            parts = line.split("|")

            if len(parts) != 4:
                continue

            order_id = parts[0]
            customer = parts[1]
            items = {}
            total = float(parts[3])

            item_parts = parts[2].split(",")

            for item in item_parts:
                details = item.split(":")

                if len(details) == 2:
                    code = details[0]
                    quantity = int(details[1])

                    if code in items:
                        items[code] = items[code] + quantity
                    else:
                        items[code] = quantity

            orders.append((order_id, customer, items, total))

    return orders


def write_report(lines):
    report_text = ""

    for line in lines:
        report_text = report_text + line + "\n"

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report_text)

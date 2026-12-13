
CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def can_sell(self, quantity):
        return quantity >= 1 and quantity <= self.stock

    def sell(self, quantity):
        if self.can_sell(quantity):
            self.stock = self.stock - quantity
            return True
        else:
            return False

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return f"{self.code:<4} {self.name:<14} {self.category:<8} {self.price:>6.2f} TRY   stock: {self.stock}"


class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []

    def add(self, item, quantity):
        if item.sell(quantity):
            line_total = item.price * quantity

            new_line = (item.code, item.name, quantity, line_total)
            self.lines.append(new_line)

            return True
        else:
            return False

    def subtotal(self):
        return sum(line[3] for line in self.lines)

    def discount(self):
        if self.subtotal() >= 300:
            return self.subtotal() * 0.10
        else:
            return 0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        items_text = ""

        for line in self.lines:
            code = line[0]
            quantity = line[2]

            if items_text == "":
                items_text = f"{code}:{quantity}"
            else:
                items_text = items_text + f",{code}:{quantity}"

        return f"{self.order_id}|{self.customer}|{items_text}|{self.total():.2f}"

    def receipt(self):
        receipt_text = f"--- Order {self.order_id}: {self.customer} ---\n"

        for line in self.lines:
            name = line[1]
            quantity = line[2]
            line_total = line[3]

            receipt_text = receipt_text + f"{quantity} x {name:<16}{line_total:>8.2f} TRY\n"

        receipt_text = receipt_text + f"Subtotal: {self.subtotal():.2f} TRY\n"
        receipt_text = receipt_text + f"Discount: {self.discount():.2f} TRY\n"
        receipt_text = receipt_text + f"Total: {self.total():.2f} TRY"

        return receipt_text

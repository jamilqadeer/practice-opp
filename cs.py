class Cart:

    def __init__(self, items):
        self.items = items

    def add_item(self, quantity):
        self.items += quantity
        print(quantity, "items added")
        print("Total Items =", self.total_items())

    def remove_item(self, quantity):
        self.items -= quantity
        print(quantity, "items removed")
        print("Remaining Items =", self.total_items())

    def total_items(self):
        return self.items


cart1 = Cart(5)

cart1.add_item(3)
cart1.remove_item(2)
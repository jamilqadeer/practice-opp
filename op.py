class Mobile:

    def __init__(self, battery):
        self.battery = battery

    def charge(self, amount):
        self.battery += amount
        print(amount, "% battery charged")
        print("Battery =", self.check_battery(), "%")

    def use_phone(self, amount):
        self.battery -= amount
        print(amount, "% battery used")
        print("Battery Left =", self.check_battery(), "%")

    def check_battery(self):
        return self.battery


phone = Mobile(50)

phone.charge(30)
phone.use_phone(20)
#5-m
class Laptop:
    def __init__(self, brand, ram ):
        self.brand = brand
        self.__ram = ram

    def get_ram(self):
        return self.__ram

    def set_ram(self, new_ram):
        if new_ram % 2 == 0:
            self.__ram = new_ram
        else:
            print("Ram notog'ri")

l1 = Laptop("Mercury", 40)

print(l1.brand)
print(l1.get_ram())

l1.set_ram(12)
print(l1.get_ram())

l1.set_ram(14)
print(l1.get_ram())

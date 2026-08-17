class Car:

    def __init__(self, brand, fuel):
        self.brand = brand    
        self.__fuel = fuel     

    def refuel(self, amount):
        self.__fuel = self.__fuel + amount
        print("Added", amount, "liters of fuel")

    def drive(self, amount):
        self.__fuel = self.__fuel - amount
        print("Used", amount, "liters of fuel")

    def check_fuel(self):
        print("Fuel remaining:", self.__fuel, "liters")


car1 = Car("McLaren", 30)
car2 = Car("Mazda", 20)
car3 = Car("BMW", 60)

print(car1.brand)
print(car2.brand)

car2.check_fuel()
car1.check_fuel()
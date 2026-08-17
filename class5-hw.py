class WashingMachine:
    
    def __init__(self, water, detergent, clothes):
        self.water = water
        self.detergent = detergent
        self.clothes = clothes

 
    def __fill_water(self):
        print("Filling water into the machine...")

    def wash_clothes(self):

        self.__fill_water()

        print("Adding detergent...")

        print("Washing the clothes...")

        print("Rinsing the clothes...")

        print("Spinning and drying the clothes...")

        print("Clothes are clean!")

machine = WashingMachine(50, 2, 10)

# machine.__fill_water()  # We cannot call it because it is hidden

machine.wash_clothes()
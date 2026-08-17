# Inheritance:
# - Inheriting some properties from previous generation

# Superclass: Parent class
# Subclass: Child class (who inherits from parent class)

class Cat:
    # initialize the properties
    def __init__(self, name, age, color, eating_habit):
        self.name = name
        self.age = age
        self.color = color
        self.eating_habit = eating_habit

    # actions
    def eat(self, food):
        print(f"{self.name} is eating... It is {food}")

    def sleep(self):
        print(f"{self.name} is sleeping...")

    def introduce(self):
        print(f"I am {self.name} and I am a {self.eating_habit} animal.")


class Lion(Cat):
    # initialize the properties
    def __init__(self, name, age, color, eating_habit, roar_sound, size, weight):
        super().__init__(name, age, color, eating_habit)

        self.roar_sound = roar_sound
        self.size = size
        self.weight = weight

    def make_sound(self):
        print(f"The lion is roaring... {self.roar_sound}")

    def run(self):
        print("The lion is running...")


# Object
lion1 = Lion("Simba", 5, "Golden", "Carnivorous", "ROAR!", "Large", 190)

# Using inherited methods
lion1.introduce()
lion1.eat("meat")
lion1.sleep()

# Using Lion's own methods
lion1.make_sound()
lion1.run()

# Printing properties
print("Color:", lion1.color)
print("Size:", lion1.size)
print("Weight:", lion1.weight, "kg")




# Another Child class / Sub class

class Tiger(Cat):
    # initialize the properties
    def __init__(self, name, age, color, eating_habit, weight, speed):
        super().__init__(name, age, color, eating_habit)
        self.weight = weight
        self.speed = speed

# Creating real animal objects

cat1 = Cat("Simba", 3, "Gray", "Carnivore")

cat1.introduce()
cat1.eat("fish")
cat1.sleep()

lion1 = Lion("Mufasa", 10, "Golden", "Carnivore", "Roarrrr", "Large", 180)

lion1.make_sound()

lion1 = Lion("Mufasa", 10, "Golden", "Carnivore", "Roarrrr", "Large", 180)

lion1.make_sound()

lion1.eat("Deer")
lion1.sleep()
lion1.introduce()


tiger1 = Tiger("Sher Khan", 8, "Orange and black", "Carnivore", 200, 60)

tiger1.run()
tiger1.hunt()

tiger1.eat("Deer")
tiger1.sleep()
tiger1.introduce()
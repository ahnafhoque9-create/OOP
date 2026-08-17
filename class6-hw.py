#=======================HOMEWORK==================================
class Animal:

    def __init__(self, name, color):
        self.name = name
        self.color = color


    def eat(self):
        print("The animal is eating.")

    def move(self):
        print("The animal is moving.")


class Fish(Animal):

    def __init__(self, name, color):
        super().__init__(name, color)


    def move(self):
        print("The fish is swimming.")


animal1 = Animal("Tiger", "Orange")
animal1.eat()
animal1.move()

fish1 = Fish("Goldfish", "Golden")
fish1.eat()
fish1.move()


class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author


    def read(self):
        print(f"Reading '{self.title}' by {self.author}.")


    def __del__(self):
        print("The school object is destroyed or deleted.")


book1 = Book("Python Basics", "Mahdee")

book1.read()



#====================THE END======================================
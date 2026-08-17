class Student:

    def __init__(self, name, grade, section):
        self.name = name
        self.grade = grade
        self.section = section


    def study(self):
        print(self.name, "is studying.")

    
    def play(self, game):
        print(self.name, "is playing", game)

    
    def coding(self):
        print(self.name, "is doing coding.")


student1 = Student("Aman", 8, "A")
student2 = Student("Tasbih", 9, "B")
student3 = Student("Zara", 7, "C")
student4 = Student("Mahdee", 10, "A")


print(student1.name)
print(student1.grade)

print(student3.name)
print(student4.section)


student1.study()
student2.play("Football")

student3.study()
student4.coding()
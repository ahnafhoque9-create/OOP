
class Person:

    def __init__(self, name, age, country):
        self.name = name
        self.age = age
        self.country = country

    def eat(self, food):
        print(f"{self.name} is eating {food}.")

    def sleep(self):
        print(f"{self.name} is sleeping.")

    def introduce(self):
        print(f"I am {self.name}. I am {self.age} years old and I live in {self.country}.")


class Student(Person):

    def __init__(self, name, age, country, grade, section, school):
        super().__init__(name, age, country)

        self.grade = grade
        self.section = section
        self.school = school

    def study(self):
        print(f"{self.name} is studying.")

    def do_homework(self):
        print(f"{self.name} is doing homework.")


student1 = Student("Ahnaf", 9, "Bangladesh", 2, "A", "Japan International Dream School and College")

student1.introduce()
student1.eat("rice")
student1.sleep()


student1.study()
student1.do_homework()


print("Grade:", student1.grade)
print("Section:", student1.section)
print("School:", student1.school)
class Person:
   
    def __init__(self, name, age):
        self.name = name
        self.age = age

   
    def work(self):
        pass   



class Teacher(Person):

    def __init__(self, name, age):
        super().__init__(name, age)

    
    def work(self):
        print(f"{self.name} is teaching students.")



class Student(Person):

    def __init__(self, name, age):
        super().__init__(name, age)

    
    def work(self):
        print(f"{self.name} is studying.")



teacher = Teacher("Mr. Tuhin", 35)
student = Student("Ahnaf", 15)

teacher.work()
student.work()
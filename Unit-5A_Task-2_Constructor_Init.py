# Unit 5A Task 2: Constructor (__init__)

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name, self.age)


s1 = Student("Ravi", 21)
s1.display()

class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Hi, I'm {self.name}."

class Student(Person):
    def introduce(self):
        return f"Hi, I'm {self.name}, and I'm a student."

person = Person("Allen")
student = Student("Mark")
print(person.introduce())
print(student.introduce())
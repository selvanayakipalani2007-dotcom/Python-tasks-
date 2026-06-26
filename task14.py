class Person:
    def show(self):
        print("I am a Person")

class Student(Person):
    def study(self):
        print("I am studying")

s = Student()
s.show()
s.study()

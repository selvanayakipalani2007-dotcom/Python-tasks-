class Student:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Student Name:", self.name)

# Create Object
s1 = Student("Yamini")
s1.display()
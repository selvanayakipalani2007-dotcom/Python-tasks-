class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Create Object
s1 = Student("Yamini", 22)

# Call Method
s1.display()
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def add_marks(self, value):
        self.marks += value
        print(value, "marks added")
        print("Total Marks =", self.get_marks())

    def remove_marks(self, value):
        self.marks -= value
        print(value, "marks removed")
        print("Total Marks =", self.get_marks())

    def get_marks(self):
        return self.marks


s1 = Student("Jamil", 80)

s1.add_marks(10)
s1.remove_marks(5)
class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def show_details(self):
        print(f"Name={self.name}\nMarks={self.marks}")
s1=Student("Smarika",90)
s2=Student("Sandesh",79)
s3=Student("Anupam",40)
s1.show_details()
s2.show_details()
s3.show_details()
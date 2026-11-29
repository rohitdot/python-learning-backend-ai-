'''Create a Student class with:
Attribute	Type
name	Instance
USN	Instance
marks	Instance
college	Class

Implement these methods:
1. display_details() – display student information.
2. calculate_total() – calculate total marks.
3. calculate_average() – calculate average marks.
4. get_grade() – return a grade based on average.
Main requirements:
- Create at least three student objects.
- Store marks for five subjects per student.
- Display all students' details.
- Display each student's total and average.
- Find the student with the highest average.
Expected output structure:
===== STUDENT MANAGEMENT SYSTEM =====

Student: Rohit
USN: 001
College: JSSATEB

Total Marks: 425
Average: 85.0
Grade: A

-------------------------------------

Student: Alex
USN: 002
College: JSSATEB

Total Marks: 390
Average: 78.0
Grade: B

-------------------------------------

Top Performer: Rohit
Highest Average: 85.0


The marks above are illustrative.

Restrictions:
- Use classes and objects.
- Use __init__().
- Use self.
- Use instance and class attributes.
- Use methods.
- No inheritance or advanced concepts yet.'''


class Student:
    college = "jssateb"

    def __init__(self, name, USN, marks):
        self.name = name
        self.USN = USN
        self.marks = marks
        self.total = 0
        self.average = 0
        self.grade = ""
        self.calculate_total()
        self.calculate_average()
        self.get_grade()

    def calculate_total(self):
        self.total = sum(self.marks)
        return self.total

    def calculate_average(self):
        self.average = self.total / len(self.marks)
        return self.average

    def get_grade(self):
        if self.average > 100 or self.average < 0:
            self.grade = ""
        elif self.average > 90:
            self.grade = "A+"
        elif self.average > 80:
            self.grade = "A"
        elif self.average > 70:
            self.grade = "B"
        elif self.average > 60:
            self.grade = "C"
        elif self.average > 50:
            self.grade = "D"
        else:
            self.grade = "F"
        return self.grade

    def display_details(self):
        print(f"student : {self.name}")
        print(f"USN : {self.USN}")
        print(f"college : {self.college}")
        print("\n\n")
        print(f"TOTAL MARKS : {self.total}")
        print(f"AVERAGE : {self.average}")
        print(f"GRADE : {self.grade}")
        print("\n\n")
        print("-----------------------------------------------")


s1 = Student("Rohit", "1JS25CS101", [85, 90, 78, 88, 92])
s2 = Student("Alex", "1JS25CS102", [75, 82, 80, 70, 85])
s3 = Student("Rahul", "1JS25CS103", [95, 92, 96, 89, 94])

print("==============STUDENT MANAGEMENT SYSTEM=============")
print("\n\n")
s1.display_details()
s2.display_details()
s3.display_details()

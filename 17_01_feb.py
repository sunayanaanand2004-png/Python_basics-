# WAP to find gcd and lcm of two numbers.

# import math

# num1=int(input("Enter first number: "))
# num2=int(input("Enter the second number: "))

# gcd=math.gcd(num1,num2)
# lcm=math.lcm(num1,num2)

# print("the gcd is: ",gcd) 
# print("the lcm is: ",lcm)

# WAP to details about an employee using class and object.

class Employee:
    def about(self):
        self.id=int(input("Enter employee id: "))
        self.name=input("Enter employee name: ")
        self.salary=int(input("Enter employee salary: "))
        self.company=input("Enter employee company: ")

    def display(self):
        print("Employee id: ",self.id)
        print("Employee name: ",self.name)
        print("Employee salary: ",self.salary)
        print("Employee department: ",self.company)

obj=Employee()
obj.about()
obj.display()

# WAP to show the details about the faculty member through class and object.(id , salary,position,yeaar of eexperience,,teaching subject)

class Faculty:
    def details(self):
        self.id=int(input("Enter faculty id: "))
        self.salary=int(input("Enter faculty salary: "))
        self.position=input("Enter faculty position: ")
        self.experience=(input("Enter faculty experience: "))
        self.subject=input("Enter faculty subject: ")

    def display(self):
        print("Faculty id: ",self.id)
        print("Faculty salary: ",self.salary)
        print("Faculty position: ",self.position)
        print("Faculty experience: ",self.experience)
        print("Faculty subject: ",self.subject)

obj=Faculty()
obj.details()
obj.display()

# WAP using constructor to show the details of vssut(university id,naac grade,no of student placed,no of department,no of faculties,year of establishment) and also include a method that display student performance year wise().

class Vssut:
    def __init__(self):
        self.id = int(input("Enter university id: "))
        self.grade = input("Enter naac grade: ")
        self.placed = int(input("Enter number of students placed: "))
        self.department = int(input("Enter number of departments: "))
        self.faculty = int(input("Enter number of faculties: "))
        self.year = int(input("Enter year of establishment: "))
        self.students = []

        
    def display_university_info(self):
        print("University id: ", self.id)
        print("Naac grade: ", self.grade)
        print("Number of students placed: ", self.placed)
        print("Number of departments: ", self.department)
        print("Number of faculties: ", self.faculty)
        print("Year of establishment: ", self.year)

    def add_student(self):
        student = {}
        student['id'] = int(input("Enter student id: "))
        student['roll'] = int(input("Enter student roll number: "))
        student['name'] = input("Enter student name: ")
        student['branch'] = input("Enter student branch: ")
        student['grade'] = input("Enter student grade: ")
        self.students.append(student)

    def display_students(self):
        for student in self.students:
            print("Student id: ", student['id'])
            print("Student roll number: ", student['roll'])
            print("Student name: ", student['name'])
            print("Student branch: ", student['branch'])
            print("Student grade: ", student['grade'])
            print()

    def check_student_performance(self):
        for student in self.students:
            if student['grade'] == 'O':
                print(f"Student {student['name']} (ID: {student['id']}) has passed with grade 'O'.")
            else:
                print(f"Student {student['name']} (ID: {student['id']}) has failed.")
        print()
obj = Vssut()
num_students = int(input("Enter the number of students: "))
for _ in range(num_students):
    obj.add_student()
obj.display_university_info()
obj.display_students()
obj.check_student_performance()
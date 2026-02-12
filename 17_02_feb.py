# average of 3 numbers using class and object

# class Average:
#     def average(a,b,c):
#         return (a+b+c)/3
    
# a=int(input("Enter first number: "))
# b=int(input("Enter second number: "))
# c=int(input("Enter third number: "))

# avg=Average.average(a,b,c)
# print("The average is: ",avg)

# WAP to show the details about a student using class and object.

# class Student:
#     def about(self):
#         self.id=int(input("Enter student id: "))
#         self.roll=int(input("Enter student roll number: "))
#         self.name=input("Enter student name: ")
#         self.branch=input("Enter student branch: ")

#     def display(self):
#         print("Student id: ",self.id)
#         print("Student roll number: ",self.roll)
#         print("Student name: ",self.name)
#         print("Student branch: ",self.branch)

# obj=Student()
# obj.about()
# obj.display()

# WAP to create class represting a circle with methods to calculate area and perimeter.

# class Circle:
#     def __init__(self):
#         self.radius = int(input("Enter radius of circle: "))
        
#     def area(self):
#         return 3.14*self.radius*self.radius
    
#     def perimeter(self):
#         return 2*3.14*self.radius
    
# obj=Circle()
# print("Area of circle: ",obj.area())
# print("Perimeter of circle: ",obj.perimeter())  

# WAP to create a class representing a shoping cart include methods for adding and removing items and calculating the total price 

# class Shopping_cart:
#     def __init__(self):
#         self.items = []
        
#     def add_item(self):
#         item = {}
#         item['name'] = input("Enter item name: ")
#         item['price'] = int(input("Enter item price: "))
#         self.items.append(item)
        
#     def remove_item(self):
#         name = input("Enter item name to remove: ")
#         for item in self.items:
#             if item['name'] == name:
#                 self.items.remove(item)
                
#     def total_price(self):
#         total = 0
#         for item in self.items:
#             total += item['price']
#         return total
    
#     def display(self):
#         for item in self.items:
#             print("Item name: ", item['name'])
#             print("Item price: ", item['price'])

# obj = Shopping_cart()
# obj.add_item()
# obj.add_item()
# obj.add_item()
# obj.display()
# obj.remove_item()
# obj.display()
# print("Total price: ", obj.total_price())


#WAP to implement inheritance of the parent class university which contains multiple child classs of autonomous colleges

# class University:
#     def __init__(self):
#         self.id = int(input("Enter university id: "))
#         self.grade = input("Enter naac grade: ")
#         self.placed = int(input("Enter number of students placed: "))
#         self.department = int(input("Enter number of departments: "))
#         self.faculty = int(input("Enter number of faculties: "))
#         self.year = int(input("Enter year of establishment: "))
#         self.students = []

#     def add_student(self):
#         student = {}
#         student['id'] = int(input("Enter student id: "))
#         student['roll'] = int(input("Enter student roll number: "))
#         student['name'] = input("Enter student name: ")
#         student['branch'] = input("Enter student branch: ")
#         student['grade'] = input("Enter student grade: ")
#         self.students.append(student)

#     def display_university_info(self):
#         print("University id: ", self.id)
#         print("Naac grade: ", self.grade)
#         print("Number of students placed: ", self.placed)
#         print("Number of departments: ", self.department)
#         print("Number of faculties: ", self.faculty)
#         print("Year of establishment: ", self.year)

#     def display_students(self):
#         for student in self.students:
#             print("Student id: ", student['id'])
#             print("Student roll number: ", student['roll'])
#             print("Student name: ", student['name'])
#             print("Student branch: ", student['branch'])
#             print("Student grade: ", student['grade'])
#             print()

#     def check_student_performance(self):
#         for student in self.students:
#             print("Student id: ", student['id'])
#             print("Student grade: ", student['grade'])
#             print()

# class College(University):
#     def __init__(self):
#         super().__init__()
#         self.name = input("Enter college name: ")
#         self.students = []

#     def add_student(self):
#         student = {}
#         student['id'] = int(input("Enter student id: "))
#         student['roll'] = int(input("Enter student roll number: "))
#         student['name'] = input("Enter student name: ")
#         student['branch'] = input("Enter student branch: ")
#         student['grade'] = input("Enter student grade: ")
#         self.students.append(student)

#     def display_college_info(self):
#         print("College name: ", self.name)
#         print("University id: ", self.id)
#         print("Naac grade: ", self.grade)
#         print("Number of students placed: ", self.placed)
#         print("Number of departments: ", self.department)
#         print("Number of faculties: ", self.faculty)
#         print("Year of establishment: ", self.year)

#     def display_students(self):
#         for student in self.students:
#             print("Student id: ", student['id'])
#             print("Student roll number: ", student['roll'])
#             print("Student name: ", student['name'])
#             print("Student branch: ", student['branch'])
#             print("Student grade: ", student['grade'])
#             print()

#     def check_student_performance(self):
#         for student in self.students:
#             print("Student id: ", student['id'])
#             print("Student grade: ", student['grade'])
#             print()

# obj = College()
# obj.add_student()
# obj.add_student()
# obj.display_college_info()
# obj.display_students()
# obj.check_student_performance()
# obj.display_university_info()
# obj.display_students()
# obj.check_student_performance()

class University:
    def __init__(self):
        self.name= input("Enter university name: ")
        self.location= input("Enter university location: ")

    def display(self):
        print("University name: ",self.name)    
        print("University location: ",self.location)

class AutonomousCollege(University):
    def __init__(self):
        super().__init__()
        self.name= input("Enter college name: ")
        self.course= input("Enter college course: ")
c1=AutonomousCollege("Tech University ","Odisha")
c2=AutonomousCollege("Tech University ","odisha")
c1.display()
c2.display() 
        
















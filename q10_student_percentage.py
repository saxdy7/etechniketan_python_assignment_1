# Q10. Accept the following inputs from the user: Student Name, Age, City,
#      Course Name, Marks in Subject 1, Marks in Subject 2, Marks in Subject 3.
#      Store all values in appropriate variables, calculate the percentage and print it.

student_name = input("Enter Student Name: ")
age = int(input("Enter Age: "))
city = input("Enter City: ")
course_name = input("Enter Course Name: ")
marks1 = float(input("Enter Marks in Subject 1: "))
marks2 = float(input("Enter Marks in Subject 2: "))
marks3 = float(input("Enter Marks in Subject 3: "))

total = marks1 + marks2 + marks3
percentage = total / 3

print("\n----- Student Details -----")
print("Name        :", student_name)
print("Age         :", age)
print("City        :", city)
print("Course      :", course_name)
print("Total Marks :", total)
print("Percentage  :", percentage, "%")

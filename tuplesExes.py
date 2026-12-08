# Exercise 1 Student Information
student_information = ("Isaac Yeboah", 30, "University of Education, Winneba", "Account", "Level 400")
# print(student_information)

#Print the student's name
print(student_information[0])

#Print the university
print(student_information[2])

#print the last two elements using slicing
print(student_information[-2:])

#check the datatype
print(type(student_information))


#Exercise 2 Tuple Operations
numbers = (10, 20, 30,40,20,50,20,60)

#1. Print the length
print(len(numbers))

#2. find the maximum value
print(max(numbers))

#3. find the minimum value
print(min(numbers))

#4. calculate the sum
print(sum(numbers))

#5 Count how many times 20 occurs
print(numbers.count(20))

#6 find the index of 40
print(numbers.index(40))

#7. check whether 100 exists
print(100 in numbers)

#8. Convert the tuple into a list
new_list = list(numbers)
print(type(new_list))

#9. Add 70 to the list
new_list.append(70)

#10. Convert the list back into a tuple
new_tuple = tuple(new_list)
print(type(new_tuple))



#Exercise 3 Tuple Unpacking

employee = ("Godson", "Software Engineer", 5000, "Ghana")
employee_name, occupation, salary, country = employee
print(f"Employee Name: {employee_name}")
print(f"Occupation: {occupation}")
print(f"Salary: {salary}")
print(f"Country: {country}")


# Tuple Mini Project- Employee Records

first_employee = ("Isaac Mensah", "Data Analytics", 60000)
second_employee = ("Enoch White", "Electrical Engineer", 75000)
third_employee = ("Zoe Bridge", "Human Resource", 1500)
employee_list = [first_employee, second_employee, third_employee]
total_salary = 0
i = 0
highest_salary = employee_list[0][2]
employee_name = employee_list[0][0]
while i < len(employee_list):
    print("=" * 30)
    print(f"Employee Name: {employee_list[i][0]}")
    print(f"Position: {employee_list[i][1]}")
    print(f"Salary: Ghc {employee_list[i][2]:,.2f}")
    print("=" * 30)
    if employee_list[i][2] > highest_salary:
        highest_salary = employee_list[i][2]
        employee_name = employee_list[i][0]
    total_salary += employee_list[i][2]
    i+=1
print(f"Total Salary: Ghc {total_salary:,.2f}")
average_salary = total_salary/len(employee_list)
print("=" * 30)
print(f"Average salary: Ghc {average_salary:,.2f}")
print("=" * 30)
print(f"Highest salary: {highest_salary:,.2f}")
print(f"Employee With the highest salary: {employee_name}")
# name = {"Cashew" ,"Apple", "Yogurt", "Banana", "Watermelon"}
# another_name ={"Guava", "Orange", "Berries", "Apple", "Yogurt"}
# print(f" Union: {name | another_name}")
# print(f" Intersect: {name & another_name}")
# print(f" Difference: {name - another_name}")
# print(f" At least one app: {name ^ another_name}")
# print(name.isdisjoint(another_name))
# # name.add("Orange")
# # name.discard((2,3,4))
# # print(len(name))
# # print(another_name)

#TUPLE EXERCISES
#==============Exercise 1
python_students = {"Godson", "Isaac", "Enoch", "Zoe", "Daniel"}
java_students = {"Isaac", "Micheal", "Zoe", "Sarah", "Daniel"}

# Print all students.
print(f"Student: {python_students | java_students}")

# Find students enrolled in both courses.
print(f"Student in both: {python_students & java_students}")

# Find students enrolled in Python only.
print(f"Student in python only: {python_students - java_students}")

# Find students enrolled in JavaScript only.
print(f"Student in java only: {java_students - python_students}")

# Find students enrolled in either course but not both.
print(f"Student in either one but not both: {python_students ^ java_students}")

# Check whether "Godson" is enrolled in Python.
print(f"Check if 'Godson enrolled in python: {'Godson' in python_students}")

# Find the total number of unique students.
print(f"Total number of unique students: {len(python_students | java_students)}")

#=========Exercise 2 Set Manipulation
products = {"Rice", "Oil", "Sugar", "Milk", "Bread"}

# Add "Eggs".
products.add("Eggs")
print(products)
print("="*30)

# Add "Tomatoes" and "Onions" together.
print("Set updated with 'Tomatoes & Onion'")
products.update(["Tomatoes", "Onions"])
print(products)
print("="*30)

# Remove "Sugar".
print("Sugar")
products.remove("Sugar")
print(products)
print("="*30)

# Try discarding "Fish" without causing an error.
products.discard("Fish")

# Check whether "Milk" exists.
print("Checking whether 'Milk' exists")
print("Milk" in products)
print("="*30)

# Print the number of products.
print("Number of products")
print(len(products))
print("="*30)

# Convert the set into a list.
print("Datatype of products before converting it into a list")
print(type(products))
print("="*30)

products_list = list(products)
print("Datatype of products after converting it into a list")
print(type(products_list))


#Mini-Project Student Course Registration System

#Requirements:
# 1. Create three sets representing students enrolled in Python, JavaScript and Database courses.
python_students= {"Isaac", "Joe", "Emma", "Ernest", "Mustapha", "Gilbert", "Robert"}
javascript_students= {"Mustapha", "Addison", "Emma", "Joseph", "Prince", "Robert", "Isaac","Gilbert"}
database_students= {"Ernest", "Mustapha", "Joe", "Zoe", "Daniel", "Evans", "Gilbert"}

# 2. Display all unique registered students.
print("="*30)
print(f"Unique students: {python_students | javascript_students | database_students}")
print("="*30)

# 3. Find students registered for all three courses.
print(f"Student registered for all 3 courses: {python_students & javascript_students & database_students}")
print("="*30)

# 4. Find students registered for Python and JavaScript.
print(f"Students who registered for Python and Javascript: {python_students & javascript_students}")
print("="*30)

# 5. Find students registered for only one course.

student_with_only_course = python_students -( javascript_students | database_students) | database_students - (python_students | javascript_students)| javascript_students -(python_students | database_students)
print(f"Students who registered for only one course: {student_with_only_course}")

# 6. Check whether a particular student is registered for Database.
print("="*30)
print(f"Checking if 'Zoe' registered for database: {'Zoe' in database_students}")

# 7. Display the total number of unique students.
print("="*30)
print(f"Number of unique students: {len(python_students | javascript_students | database_students)}")

# Bonus challenge: Allow a user to enter a new student's name and course, then add that student to the appropriate set. Prevent duplicate registrations within the same course.
print("="*30)
option = input("Want to add new student to a particular course? (y/n): ").strip().lower()
if option == "y":
    student_name = input("Enter student name: ").strip().title()
    course_name = input("Enter course name: ").strip().lower()
    if not student_name:
        print("Student name can not be empty")
    elif course_name == "python":
        if student_name in python_students:
            print(f"Student name already exist in the {course_name.title()} course list")
        else:
            python_students.add(student_name)
            print("Student registered successfully for python")
    elif course_name == "javascript":
        if student_name in javascript_students:
            print(f"Student name already exists in the {course_name.title()} course list")
        else:
            javascript_students.add(student_name)
            print("Student registered successfully for javascript")
    elif course_name == "database":
        if student_name in database_students:
            print(f"Student name already exists in the {course_name.title()} course list")
        else:
            database_students.add(student_name)
            print("Student registered successfully for database")
    else:
        print("Invalid course name")

elif option == "n":
    print("="*30)
    print("Thank you for using this program")
else:
    print("Invalid option")

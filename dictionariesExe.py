# student__details = {"name": "Godson Kumi Ebo Arthur",
#                    "age": 35,
#                    ("course","program"): "Computer Science",
#                    }
#
# #print(student_details.get("town","Name not found"))
# #adding key:value pair
# # student_details["School"] = "UMaT"
# # student_details["age"] = 23
#
# # student_details.update({
# #     "name": "Isaac Kojo Yeboah",
# #     "age": 32,
# #     "course": "Human Resources",
# #     "School": "UCC",
# #     "Town": "Swedru"
# #
# # })
#
# #removing specific item with pop()
# # print(student_details.pop("age"))
#
#
# # popitem() remove the
# # print(student_details.popitem())
#
# #delete a specific item with del
# # del student_details["School"]
#
# #clearing or deleting all the items in the dictionary
# # student_details.clear()
#
#
# # student_keys = student_details.keys()
# # print(type(student_keys))
# # print(student_details.values())
# # print(list(student_details.items()))
#
# #copying a dictionary using copy()
# # new_student_details = student_details.copy()
# # new_student_details["Job Title"] = "Accountant"
# # print(len(student_details))
# # print(len(new_student_details))
#
#
# # #key loops
# # for key in student_details:
# #     print(f"{key} : {student_details[key]}")
# #
# # #value loops
# # for value in student_details.values():
# #     print(f"= = {value}")
# #
# #
# # #key value pair looping
# # for key,value in student_details.items():
# #     print(f"{key} : {value}")
#
#
# # #Existence of key
# # print("School" in student_details)
# #
# # #existence of value in
# # print("Isaac Kojo Yeboah" in student_details.values())
# # print(student_details)
# student_details ={ "student1": {"name": "Godson Kumi Ebo Arthur",
#                    "age": 35,
#                    "course": "Computer Science",
#                    },
#                    "student2": {
#                        "name": "Bernard Koomson",
#                        "age": 35,
#                        "course": "Data Science",
#                        "School": "Legon"},
#                    "student3" : {
#                        "name": "Kenneth Owusu",
#                        "age": 30,
#                        "course": "Information System",
#                        "school": "KNUST",
#                    },
#                    "student4" : {
#                        "name": "Evans Baffoe",
#                        "age":20,
#                        "course":"Data Analysis",
#                        "school": "UMaT"}
#                    }
# for key in student_details:
#     print(f"{key} : {student_details[key]}")
# print(student_details.get("student1")["age"])
# print(student__details)


''' Exercise 1 Student Profile'''

student_profile = {
    "name": "Zaddy",
    "age": 22,
    "university": "UPSA",
    "course": "Computer Engineering",
    "level":200,
    "country": "south africa"
}
print("=" *40)
# Print the entire dictionary.
print(f"Student Profile: {student_profile}")
print("=" *40)
# Print the student's name.
print(f"Student name: {student_profile["name"]}")
print("=" *40)
# Print the university.
print(f"University: {student_profile.get("university")}")
print("=" *40)
# Retrieve the student's email using get(), with "Email not provided" as the default.
print(f"Email: {student_profile.get("email", "Email not provided")}")
print("=" *40)
# Add an "email" key.
student_profile["email"] = "zaddy@gmail.com"
print(f"After the email was added {student_profile}")
print("=" *40)
# Update the student's level.
student_profile["level"] = 400
print(f"After the level was update {student_profile}")
print("=" *40)
# Check whether "course" exists.
print(f'Is the course available: {"course" in student_profile.keys()}')
print("=" *40)
# Print the number of key-value pairs.
print(f"The length or size of the items in the student profile: {len(student_profile)}")


#===============================================================================================================


'''Exercise 2 Dictionary Manipulation'''
products = {
    "Rice": 250,
    "Oil" : 180,
    "Sugar" : 90,
    "Milk" : 120
}
# Print all dictionary keys.
print("=" *40)
print(f"The Keys of the product dict: {products.keys()}")
# Print all dictionary values.
print("=" *40)
print(F"The values from the products dict: {products.values()}")
# Print all key-value pairs.
print("=" *40)
print(f"keys :Values")
for key, value in products.items():
    print(f"{key}: {value}")
# Add "Bread": 35.
print("=" *40)
products["Bread"] =35
print(f"Products display after adding the Bread: {products}")
# Update the price of Rice to 280.
print("=" *40)
products["Rice"] = 280
print(f"Products displayed after updating the Rice: {products}")
# Remove Sugar using pop().
print("=" *40)
print(f"{products.pop('Sugar')}")
print(f"Products displayed after the popping out the Sugar: {products}")
# Check whether "Milk" exists.
print("=" *40)
print(f"Checking whether 'Milk' exists in the products: {'Milk' in products}")
# Calculate the total value of all products.
print("=" *40)
total = 0
for value in products.values():
    total += value
print(f"The total pf the products: {total}")
# Display the number of products.
print("=" *40)
print(f"Displaying the number of products: {len(products)}")


#===============================================================================================================


'''Exercise 3 Employee Records'''
employees = {
    "EMP001" :{
        "name" : "Godson",
        "position": "Backend Developer",
        "salary": 5000
    },
    "EMP002" : {
        "name" : "Isaac",
        "position": "Data Analyst",
        "salary": 4500
    },
    "EMP003" : {
        "name": "Zoe",
        "position": "HR Manager",
        "salary" : 6000
    }
}
# Print Godson's salary.
print("=" *40)
print(f"Godson's Salary: Ghc {employees.get('EMP001')['salary']}")
# Print Isaac's position.
print("=" *40)
print(f"Displaying Isaac's position: {employees.get('EMP002').get('position')}")
# Update Zoe's salary to 6500.
print("=" *40)
print(f"Zoe's Salary before updating: {employees.get('EMP003').get('salary')}")
employees['EMP003']['salary'] = 6500
print(f"Zoe's Salary after updating: {employees.get('EMP003').get('salary')}")
# Add a new employee with ID "EMP004".
print("=" *40)
employees['EMP004'] ={
    "name": "Frank",
    'position': 'Software Engineer',
    'salary': 8000
}
print("=" *40)
# Display all employees using a loop.
for key, value in employees.items():
    print(f"{key}: {value}")
# Calculate the total salary.
print("=" *40)
total_salary = 0
for key in employees.keys():
    total_salary += employees[key]['salary']
print(f"Total salary: Ghc {total_salary}")
# Calculate the average salary.
print("=" *40)
print(f"The Average salary: Ghc {total_salary/len(employees)}")
# Find the employee with the highest salary.
print("=" *40)
highest_salary = employees['EMP001']['salary']
for key in employees:
    if employees[key]['salary'] > highest_salary:
        highest_salary = employees[key]['salary']
print(f"The Highest employee is {employees[key]['name']}")
print(f"The Highest salary is {highest_salary}")
print("=" *40)


#===============================================================================================================



'''Mini Project--Smart Business Inventory System'''

inventory ={
    "PROD001":{
        "name": "Rice",
        "price": 250,
        "quantity": 20
    },
    "PROD002": {
        "name": "Cooking Oil",
        "price": 180,
        "quantity": 15
    }
}
print("=" * 40)
option_number = 1
while option_number > 0:
    print("""    1. Display all products.
    2. Add a new product.
    3. Update a product's price.
    4. Update product quantity.
    5. Remove a product
    6. Search for a product using its ID.
    7. Calculate the total inventory value (price × quantity for every product).
    8. Display the total number of products.
    0.To exit
    """)
    print("=" * 40)
    option_number = int(input("Select an option: "))
    if option_number == 1:
        # 1. Display all products.
        for key in inventory:
            print(f"{key} :{inventory[key]} ")
        print("=" * 40)
    # 2. Add a new product.
    elif option_number == 2:
        number_of_product_wants_to_add = int(input("Enter the number of product you want to add: "))
        while number_of_product_wants_to_add > 0:
            product_name = input("Enter product name: ").strip().title()
            if product_name in inventory.values():
                print(f"{product_name} already exists!!!")
            product_price = int(input("Enter product price: "))
            product_quantity = int(input("Enter product quantity: "))
            if product_price < 0 or product_quantity < 0:
                print(f"{product_name} price and quantity cannot be negative!!!")
                exit()
            else:
                inventory[f"PROD00{len(inventory)+1}"] = {
                "name": product_name,
                "price": product_price,
                "quantity": product_quantity
            }
            number_of_product_wants_to_add -= 1
        for key in inventory:
            print(f"{key} : {inventory[key]}")
        print("=" *40)

# 3. Update a product's price.

    elif option_number == 3:
        print("=" * 40)
        product_id = input("Enter the number part of the product ID [PROD+' ']: ").strip()
        product_id = "PROD" + product_id
        if product_id in inventory:
            product_price = int(input("Enter product price: "))
            if product_price < 0:
                print(f"{product_id} price cannot be negative!!!")
            else:
                inventory[product_id]['price'] = product_price
                print(f"Product with ID {product_id} price has been updated successfully!!!")
        else:
            print(f"Product with the ID {product_id} does not exist!!!")
# 4. Update product quantity.

    elif option_number == 4:
        print("=" * 40)
        product_id = input("Enter the number part of the product ID [PROD+' ']: ").strip()
        product_id = "PROD" + product_id
        if product_id in inventory:
            product_quantity = int(input("Enter product4's new quantity: "))
            if product_quantity < 0:
                print(f"{product_id} quantity cannot be negative!!!")
            else:
                inventory[product_id]['quantity'] = product_quantity
                print(f"Product with ID {product_id} quantity has been updated successfully!!!")
        else:
            print(f"Product with the ID {product_id} does not exist!!!")

# 5. Remove a product.

    elif option_number == 5:
        print("=" * 40)
        product_id = input("Enter the number part of the product ID [PROD+' ']: ").strip()
        product_id = "PROD" + product_id
        if product_id in inventory:
            inventory.pop(product_id)
            print(f"Product with ID {product_id} has been removed successfully!!!")
        else:
            print(f"Product with the ID {product_id} does not exist!!!")

# 6. Search for a product using its ID.
    elif option_number == 6:
        print("=" * 40)
        product_id = input("Enter the number part of the product ID [PROD+' ']: ").strip()
        product_id = "PROD" + product_id
        if product_id in inventory:
            print(f"The product with ID {product_id} has been found: \n{inventory[product_id]}")
        else:
            print(f"Product with the ID {product_id} does not exist!!!")

# 7. Calculate the total inventory value (price × quantity for every product).
    elif option_number == 7:
        print("=" *40)
        total_inventory_value = 0
        for key in inventory:
            total_inventory_value += (inventory[key]['price'] * inventory[key]['quantity'])
        print(f"Total Inventory Value: Ghc {total_inventory_value:,.2f}")
# 8. Display the total number of products.
    elif option_number == 8:
        print("=" * 40)
        print(f"The total number of products: {len(inventory)}")
        print("=" *40)
    elif option_number == 0:
        print("=" * 40)
        print("Thank you for using this program!")
        break
    else:
        print("=" * 40)
        print("Enter a valid option!!!")


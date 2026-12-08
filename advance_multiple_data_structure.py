# Exercise 1
products = [
    {
        "id": "PROD001",
        "name": "Rice",
        "price": 250,
        "quantity": 20},
    {
        "id": "PROD002",
        "name": "Cooking Oil",
        "price": 180,
        "quantity": 15
    },
    {
        "id" : "PROD003",
        "name" : "Milk",
        "price": 1200,
        "quantity": 30
    }
]

# Display all product names.
# Display products with prices above GH₵150.
# Calculate the total number of units in stock.
# Calculate the total inventory value.
# Find the most expensive product
# Find the cheapest product.



print("=" * 40)
for product in products:
    print(f" {product['name']}")
print("=" * 40)
for product in products:
    if product['price'] > 150:
        print(product)
print("=" * 40)
total_units = 0
for product in products:
    total_units += product['quantity']
print(f"The total unit: {total_units}")
print("=" * 40)
total_inventory_value = 0
for product in products:
    total_inventory_value += product['quantity'] * product['price']
print(f"The total inventory value: Ghc {total_inventory_value}")
print("=" * 40)
expensive_unit = products[0]["price"]
expensive_product  = products[0]['name']
for product in products:
    if product['price'] > expensive_unit:
        expensive_unit = product['price']
        expensive_product = product['name']
# print(f"The expensive product: {expensive_unit}")
print(f"The expensive product: {expensive_product}")
print("=" * 40)
cheapest_unit = products[0]["price"]
cheapest_product = products[0]['name']
for product in products:
    if product['price'] < cheapest_unit:
        cheapest_unit = product['price']
        cheapest_product = product['name']
print(f"The cheapest product: {cheapest_product}")
print("=" * 40)


# Exercise 2
'''Create a list containing at least four student dictionaries. Each student should have:
- Student ID
- Name
- Course
- A list of three scores
Then:
1. Display all students.
2. Calculate each student's average score.
3. Find the student with the highest average.
4. Find students whose averages are at least 50.
5. Calculate the overall class average.'''

student_records = [
    {
        "id": "STU001",
        "name": "Isaac",
        "course": 'Computer Engineering',
        "scores": [80, 78, 71]

     },{
        "id": "STU002",
        "name": "Evans",
        "course": 'Cyber Security',
        "scores": [68, 23, 57]
    },{
        "id": "STU003",
        "name": "Zoe",
        "course": 'Electrical Engineering',
        "scores": [80, 73, 95]

    },{
        "id": "STU004",
        "name": "Edith",
        "course": 'Chemical Engineering',
        "scores": [70, 78, 71]
    },{
        "id": "STU005",
        "name": "Esther",
        "course": 'Mechanical Engineering',
        "scores": [90, 8, 61]
    }
]
print('=' * 40)
print(f"Students available:")
for student in student_records:
    print(f" {student}")
print("=" * 40)
student_average_score = 0
student_average_score_dict =[]
print(f"Student name : Student Average Score")
for student in student_records:
    student_average_score = sum(student['scores']) /len(student['scores'])
    print(f"{student['name']} : {student_average_score:.2f}")
    name = student['name']
    average_score = student_average_score
    student_average_score_dict.append({ "name" : student['name'], "average" :  average_score})
print(student_average_score_dict)

print("=" * 40)
highest_average_score = student_average_score_dict[0]["average"]
highest_average_student = student_average_score_dict[0]["name"]
lowest_average_score = student_average_score_dict[0]["average"]
lowest_average_student = student_average_score_dict[0]["name"]
total_class_average = 0
for student in student_average_score_dict:
    total_class_average += student['average']
    if student['average'] > highest_average_score:
        highest_average_score = student["average"]
        highest_average_student = student["name"]
    if student['average'] < lowest_average_score:
        lowest_average_score = student["average"]
        lowest_average_student = student["name"]
    # print(f"The highest average score is {highest_average_score:.2f}")
print(f"The student with the highest average student is {highest_average_student}")
print("=" * 40)
print(f"The student with the lowest average score is {lowest_average_student}")
# for average_score in student_average_score_dict:
#     pass
print("=" * 40)
print(f"The total class average is {total_class_average:.2f}")




'''Mini-project — Business Sales and Inventory Analyzer

Combine your previous inventory and dictionary knowledge to build a program that:
- Stores multiple products.
- Records product prices and stock quantities.
- Records sales quantities.
- Calculates revenue from sales.
- Updates stock after a sale.
- Identifies products with low stock.
- Displays total revenue and remaining inventory value.'''

products = [
    {
        "id": "PROD001",
        "name": "Rice",
        "price": 250,
        "quantity": 2},
    {
        "id": "PROD002",
        "name": "Cooking Oil",
        "price": 180,
        "quantity": 5
    },
    {
        "id" : "PROD003",
        "name" : "Milk",
        "price": 1200,
        "quantity": 30
    }
]

def store(my_product_list):
    number_of_product = int(input("Enter the number of products you want to store: "))
    while number_of_product > 0:
        product_name = input("Enter the product name: ").strip().title()
        if not product_name:
            print("Please enter a product name.")
        product_price = float(input("Enter the product price: "))
        product_quantity = int(input("Enter the product quantity: "))
        if product_price <= 0 or product_quantity < 0:
            print("Enter a valid price or quantity value.")
        product_id = len(products) + 1
        product_id = str(product_id)
        product_id = f"PROD00{product_id}"
        for pro in products:
            if pro["id"] == product_id:
                product_id = int(product_id[-1]) +1
                product_id = F"PROD{str(product_id)}"
            else:
                my_product_list.append({
                    "id" : product_id,
                    "name" : product_name,
                    "price" : product_price,
                    "quantity" : product_quantity
                })
                break
        number_of_product -= 1
    return my_product_list
#
def totalrevenue(my_product_list):
    total_revenue = 0
    for product in my_product_list:
        total_revenue += product['price'] * product['quantity']
    return total_revenue


def sale_quantity(my_product_list):
    total_sale = 0
    product_name = input("What is the name of the product you want to buy: ").strip().title()
    for pro in my_product_list:
        # print(pro["name"])
        # print(product_name)
        if product_name in pro['name']:
            quantity_buying  = int(input("Enter the quantity you are buying: "))
            if quantity_buying > pro['quantity']:
                print("Please enter a valid quantity.")
                print(f"You can not buy more than {pro['quantity']} items.")
            else:
                total_sale = pro['price'] * quantity_buying
                print("Sales executed successfully.")
                pro['quantity'] = pro['quantity'] - quantity_buying
                print(f"=========={pro['quantity']} items remaining==========")


        else:
            continue
    totalrevenue(my_product_list)

    return total_sale


def updatestock(my_product_list):
    product_name = input("Enter the name of the product you want to update it's stock: ").strip().title()
    for pro in my_product_list:
        if product_name in pro['name']:

            if pro['quantity'] <= 0:
                print(f"This is the number of quantity available {pro['quantity']}")
                print(f"{pro['name']} is out of stock.")
                product_quantity = int(input("Restock: "))
                pro['quantity'] = product_quantity
                print(f"{pro['name']} has stocked successfully.")
            else:
                print(f"This is the number of quantity available == {pro['quantity']}")
                product_quantity = int(input(f"Update the quantity of {pro['name']} available: "))
                pro['quantity'] = product_quantity
                print(f"{pro['name']} quantity has updated successfully.")
        else:
            continue
    return my_product_list
# print(updatestock(products))

def lowstock(my_product_list):
    for pro in my_product_list:
        if pro['quantity'] <= 5:
            print(f"{pro['name']} is on low stock.")
        else:
            continue
# lowstock(products)




# Exercise 1
products = [
    {
        "id": "PROD001",
        "name": "Rice",
        "price": 250,
        "quantity": 20},
    {
        "id": "PROD002",
        "name": "Cooking Oil",
        "price": 180,
        "quantity": 15
    },
    {
        "id" : "PROD003",
        "name" : "Milk",
        "price": 1200,
        "quantity": 30
    }
]

# Display all product names.
# Display products with prices above GH₵150.
# Calculate the total number of units in stock.
# Calculate the total inventory value.
# Find the most expensive product
# Find the cheapest product.



print("=" * 40)
for product in products:
    print(f" {product['name']}")
print("=" * 40)
for product in products:
    if product['price'] > 150:
        print(product)
print("=" * 40)
total_units = 0
for product in products:
    total_units += product['quantity']
print(f"The total unit: {total_units}")
print("=" * 40)
total_inventory_value = 0
for product in products:
    total_inventory_value += product['quantity'] * product['price']
print(f"The total inventory value: Ghc {total_inventory_value}")
print("=" * 40)
expensive_unit = products[0]["price"]
expensive_product  = products[0]['name']
for product in products:
    if product['price'] > expensive_unit:
        expensive_unit = product['price']
        expensive_product = product['name']
# print(f"The expensive product: {expensive_unit}")
print(f"The expensive product: {expensive_product}")
print("=" * 40)
cheapest_unit = products[0]["price"]
cheapest_product = products[0]['name']
for product in products:
    if product['price'] < cheapest_unit:
        cheapest_unit = product['price']
        cheapest_product = product['name']
print(f"The cheapest product: {cheapest_product}")
print("=" * 40)


# Exercise 2
'''Create a list containing at least four student dictionaries. Each student should have:
- Student ID
- Name
- Course
- A list of three scores
Then:
1. Display all students.
2. Calculate each student's average score.
3. Find the student with the highest average.
4. Find students whose averages are at least 50.
5. Calculate the overall class average.'''

student_records = [
    {
        "id": "STU001",
        "name": "Isaac",
        "course": 'Computer Engineering',
        "scores": [80, 78, 71]

     },{
        "id": "STU002",
        "name": "Evans",
        "course": 'Cyber Security',
        "scores": [68, 23, 57]
    },{
        "id": "STU003",
        "name": "Zoe",
        "course": 'Electrical Engineering',
        "scores": [80, 73, 95]

    },{
        "id": "STU004",
        "name": "Edith",
        "course": 'Chemical Engineering',
        "scores": [70, 78, 71]
    },{
        "id": "STU005",
        "name": "Esther",
        "course": 'Mechanical Engineering',
        "scores": [90, 8, 61]
    }
]
print('=' * 40)
print(f"Students available:")
for student in student_records:
    print(f" {student}")
print("=" * 40)
student_average_score = 0
student_average_score_dict =[]
print(f"Student name : Student Average Score")
for student in student_records:
    student_average_score = sum(student['scores']) /len(student['scores'])
    print(f"{student['name']} : {student_average_score:.2f}")
    name = student['name']
    average_score = student_average_score
    student_average_score_dict.append({ "name" : student['name'], "average" :  average_score})
print(student_average_score_dict)

print("=" * 40)
highest_average_score = student_average_score_dict[0]["average"]
highest_average_student = student_average_score_dict[0]["name"]
lowest_average_score = student_average_score_dict[0]["average"]
lowest_average_student = student_average_score_dict[0]["name"]
total_class_average = 0
for student in student_average_score_dict:
    total_class_average += student['average']
    if student['average'] > highest_average_score:
        highest_average_score = student["average"]
        highest_average_student = student["name"]
    if student['average'] < lowest_average_score:
        lowest_average_score = student["average"]
        lowest_average_student = student["name"]
    # print(f"The highest average score is {highest_average_score:.2f}")
print(f"The student with the highest average student is {highest_average_student}")
print("=" * 40)
print(f"The student with the lowest average score is {lowest_average_student}")
# for average_score in student_average_score_dict:
#     pass
print("=" * 40)
print(f"The total class average is {total_class_average:.2f}")




'''Mini-project — Business Sales and Inventory Analyzer

Combine your previous inventory and dictionary knowledge to build a program that:
- Stores multiple products.
- Records product prices and stock quantities.
- Records sales quantities.
- Calculates revenue from sales.
- Updates stock after a sale.
- Identifies products with low stock.
- Displays total revenue and remaining inventory value.'''

products = [
    {
        "id": "PROD001",
        "name": "Rice",
        "price": 250,
        "quantity": 2},
    {
        "id": "PROD002",
        "name": "Cooking Oil",
        "price": 180,
        "quantity": 5
    },
    {
        "id" : "PROD003",
        "name" : "Milk",
        "price": 1200,
        "quantity": 30
    }
]

def store(my_product_list):
    number_of_product = int(input("Enter the number of products you want to store: "))
    while number_of_product > 0:
        product_name = input("Enter the product name: ").strip().title()
        if not product_name:
            print("Please enter a product name.")
        product_price = float(input("Enter the product price: "))
        product_quantity = int(input("Enter the product quantity: "))
        if product_price <= 0 or product_quantity < 0:
            print("Enter a valid price or quantity value.")
        product_id = len(products) + 1
        product_id = str(product_id)
        product_id = f"PROD00{product_id}"
        for pro in products:
            if pro["id"] == product_id:
                product_id = int(product_id[-1]) +1
                product_id = F"PROD{str(product_id)}"
            else:
                my_product_list.append({
                    "id" : product_id,
                    "name" : product_name,
                    "price" : product_price,
                    "quantity" : product_quantity
                })
                break
        number_of_product -= 1
    return my_product_list
#
def totalrevenue(my_product_list):
    total_revenue = 0
    for product in my_product_list:
        total_revenue += product['price'] * product['quantity']
    return total_revenue


def sale_quantity(my_product_list):
    total_sale = 0
    product_name = input("What is the name of the product you want to buy: ").strip().title()
    for pro in my_product_list:
        # print(pro["name"])
        # print(product_name)
        if product_name in pro['name']:
            quantity_buying  = int(input("Enter the quantity you are buying: "))
            if quantity_buying > pro['quantity']:
                print("Please enter a valid quantity.")
                print(f"You can not buy more than {pro['quantity']} items.")
            else:
                total_sale = pro['price'] * quantity_buying
                print("Sales executed successfully.")
                pro['quantity'] = pro['quantity'] - quantity_buying
                print(f"=========={pro['quantity']} items remaining==========")


        else:
            continue
    totalrevenue(my_product_list)

    return total_sale


def updatestock(my_product_list):
    product_name = input("Enter the name of the product you want to update it's stock: ").strip().title()
    for pro in my_product_list:
        if product_name in pro['name']:

            if pro['quantity'] <= 0:
                print(f"This is the number of quantity available {pro['quantity']}")
                print(f"{pro['name']} is out of stock.")
                product_quantity = int(input("Restock: "))
                pro['quantity'] = product_quantity
                print(f"{pro['name']} has stocked successfully.")
            else:
                print(f"This is the number of quantity available == {pro['quantity']}")
                product_quantity = int(input(f"Update the quantity of {pro['name']} available: "))
                pro['quantity'] = product_quantity
                print(f"{pro['name']} quantity has updated successfully.")
        else:
            continue
    return my_product_list
# print(updatestock(products))

def lowstock(my_product_list):
    for pro in my_product_list:
        if pro['quantity'] <= 5:
            print(f"{pro['name']} is on low stock.")
        else:
            continue
# lowstock(products)





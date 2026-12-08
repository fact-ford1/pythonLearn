#Exercise 1 Greeting message

def welcome_user():
    name = input("Enter your name: ").strip().title()
    print(f"You're Welcome! {name}")

welcome_user()


def greet_user(name):
    print(f"Hello, {name}. Welcome")
greet_user("Isaac")

## Exercise 2 Addition function

def add_numbers(num_1, num_2):
    return num_1 + num_2

sum_of_numbers = add_numbers(1, 50)

def compare(a):
    b =  a * 100
    if b > 500:
        print("Too high")
    else:
        print("Too low")

compare(sum_of_numbers)

# ## Exercise 3 Even or Odd
def even_odd_checker(number):
    if number == 0:
        print(f"{number} is Zero")
    elif number % 2 == 0:
        print(f"{number} is an even number")
    else:
        print(f"{number} is an odd number")


even_odd_checker(0.0)


#
# ## Exercise 4 Area Calculator and identify shape
def area_calc(height, width):
    area = height * width
    if height == width:
        shape = f"The shape is SQUARE"

    else:
        shape = F"The shape is RECTANGLE"
    return F"The shape is {shape}", f"The area is {area} "

print(area_calc(10, 100))


# ## Exercise 5 Discount Calculator

def discount_calculator(amount):
    if amount >= 1000:
        discount = 10
    elif amount >=500:
        discount = 5
    else:
        discount = 0
    return f"This discount offered is {discount}%"

print(discount_calculator(1500))
print(discount_calculator(750))
print(discount_calculator(300))



#Functions Mini Project Employee Salary Calculator
def employee_salary_calculator():

    name  = input("Enter employee name: ").strip().title()

    salary = float(input("Enter employee salary: "))

    allowance = float(input("Enter employee allowance: "))

    def gross_salary(total_amount, additional):
        return total_amount + additional

    gross_salary = gross_salary(salary, allowance)

    def percent_of_gross_salary(value):
        return (5.0 / 100) * value

    percent_of_gross_salary = percent_of_gross_salary(gross_salary)

    def net_salary(percent, pay):
        return pay - percent
    net_salary = net_salary(percent_of_gross_salary, gross_salary)

    print("=" * 10 +"SALARY REPORT" + "=" * 10)
    print(f"Employee Name: {name}\n")
    print(f"Basic Salary: Ghc {salary:,.2f}")
    print(f"Allowance: Ghc {allowance:,.2f}")
    print(f"Gross: Ghc {gross_salary:,.2f}")
    print(f"Deduction 5%: Ghc {percent_of_gross_salary:,.2f}\n")

    print(f"Net Salary: {net_salary:,.2f}")
    print("=" * 32)
employee_salary_calculator()


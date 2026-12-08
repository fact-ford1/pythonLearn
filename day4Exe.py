# print(f" === Personal Information Collector === ")
# firstName = input("Enter your first name: ").strip().title()
# lastName = input("Enter your last name:").strip().title()
# fullName = firstName + " " + lastName
# age = int(input("Enter your age: "))
# country = input("Enter your country: ").strip().title()
# phoneNumber = input("Enter your Phone Number: ").strip().title()
#
#
# print("=" * 35)
# print(f"\t\t -- Personal Information -- ")
# print("=" * 35)
# print(f" Full Name: {fullName}")
# print(f" Age: {age} ")
# print(f"Country: {country}")
# print(f"PhoneNumber: {phoneNumber}")
# print("=" * 35)


## EXERCISE 2

# firstNumber = int(input("Enter the first number: "))
# secondNumber = int(input("Enter the second number: "))
#
# addition = firstNumber + secondNumber
# substraction = firstNumber - secondNumber
# multiplication = firstNumber * secondNumber
# division = firstNumber / secondNumber
# floorDivision = firstNumber // secondNumber
# remainder = firstNumber % secondNumber
# exponential = firstNumber ** secondNumber
#
# print("=" * 45)
# print(f'\t --- Normal Arithmetic Calculator --- ')
# print("=" * 45)
# print(f"Addition: {addition}")
# print(f"Substraction: {substraction}")
# print(f"Multiplication: {multiplication}")
# print(f"Division: {division}")
# print(f"Floor Division: {floorDivision}")
# print(f"Remainder: {remainder}")
# print(f"Exponentiation: {exponential}")
# print("=" * 45)

# ## EXERCISE 3
#
# productName = input("Enter the name of the product: ").strip().title()
# price = float(input("Enter the price of the product: "))
# quantityBought = int(input("Enter the quantity of the product bought: "))
# amountPaid = float(input("Enter the amount paid to the Saler: "))
# remainingAmount = 0
# totalCost = price * quantityBought
# change = amountPaid - totalCost
# amountSufficient = amountPaid >= totalCost
# if not amountSufficient:
#     remainingAmount = totalCost - amountPaid
#
# print("=" * 35)
# print(f"\t --- Receipt --- ")
# print("=" * 35)
# print(f"Product Name: {productName}")
# print(f"Unit Price: Ghc {price}")
# print(f"Quantity Bought: {quantityBought}")
# print(f"Amount Paid: Ghc {amountPaid}")
# print(f"Total Cost: Ghc {totalCost}")
# print(f"Payment Sufficient: {amountSufficient}")
# print(f"Change: Ghc {change}")
# print(f"Remaining Amount: Ghc {remainingAmount}")
#
# print("=" * 35)

#### EXE 4 Employee Salary

employeeName = input("Enter employee name: ")
basicSalary = float(input("Enter basic salary: "))
allowance = float(input("Enter allowance: "))
bonus = float(input("Enter bonus: "))

totalSalary = basicSalary + allowance + bonus

print("=" * 35)
print(f" --- Employee Salary Breakdown --- ")
print("=" * 35)
print(F"Employee Name: {employeeName}")
print(f"Basic Salary: Ghc {totalSalary:,.2f}")
print(f"Allowance: Ghc {allowance:,.2f}")
print(f"Bonus: Ghc {bonus:,.2f}")
print("-" * 35)
print(f"Total Salary: Ghc {totalSalary:,.2f}")
print("=" * 35)
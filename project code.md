## Day 1 revised project code
customerFullName = input("Enter your Full name: ")
customerAge = int(input("Enter your age: "))
customerPhoneNumber = input("Enter your phone number: ")
customerAccountBalance = float(input("Enter your account balance: "))
isAccount_active = input("Is your account active(yes/no): ").lower()

account_status = isAccount_active == "yes"
print("========================================")
print("********* Customer Profile ************")
print(f"Name: {customerFullName}")
print(f"Age: {customerAge}")
print(f"Phone Number: {customerPhoneNumber}")
print(f"Account Balance: {customerAccountBalance:.2f} ")
print(f"Active Account: {account_status}")
print("========================================")





## Day 2 mini-project--Retail Transaction calculator

#the system should calculate the totals, discounts and change

productName = input("Enter the product name: ")
productPrice = float(input("Enter the price of the product: "))
productQuantity = int(input("Enter the quantity of the product bought: "))
percentageDiscount = float(input("Enter the percentage discount[10%]: "))

subtotal = productPrice * productQuantity
discountAmount = (percentageDiscount/100) * subtotal
finalBill = subtotal - discountAmount
amountPaid  = 1000
change = amountPaid - finalBill
paymentSufficient = amountPaid >= finalBill


print("==============================================")
print("************ FORD RETAIL VENTURE ************")
print("==============================================")

print(f"Product Name: {productName}")
print(f"Product Price: {productPrice}")
print(f"Quantity Bought: {productQuantity}")
print(f"Discount Percentage: {percentageDiscount}%")
print(f"Amount Paid: GHc {amountPaid}")
print(f"Total without Discount: GHc {subtotal}")
print(f"Discount Amount: GHc {discountAmount}")
print(f"Final Bill Paid: GHc {finalBill}")
print(f"Change/Balance: GHc {change}")
print(f"Payment Sufficient: {paymentSufficient}")

print("==============================================")

Day 2 Knowledge check
1. What's the difference between / and //?
Answer: The / after dividing, gives you the whole number with it decimal part like 2.4, 23.43
while the // after dividing, gives you the whole number part and ignores the decimal part like instead of 2.4 or 23.43 it will give you 2 or 23
2. What does % return, and give me one practical use case?
Answer: The % works like the division but instead of giving the 2.4 or 23.43, it will give the remainder after the denominator goes into numerator of number of times. NOTE:It can be used to change if the numerator is even or odd number.
3. What's the difference between = and ==?
Answer: The = is an assignment operator thus it is used to assign a value to a variable(e.g) nameFull = "John" while the == is a comparison operator returns a boolean value(True/ False).(e.g) "John" == fullName
4. When would you use "and" instead of "or"?
Answer: I would use "and" if i want both the left side and the right side to be True in the comparing condition. But with "or" one of the side has to be True.
5. Why is customer_phone = "0241234567" better than storing the phone number as an integer?
Answer: because is an identifier not quantities used in arithmetic or calculation.





## Day 3

#### Exercise 1

word = "PROGRAMMING"
#The first character
print(word[0])
#The last Character
print(word[-1])
#The Third Character
print(word[2])
#The first four characters
print(word[0:4])
#The last four characters
print(word[-4:])
#The reverse string
print(word[::-1])
#Every second character
print(word[1::2])


### Exe 2
customer = "    gOdSoN kUmI aRtHuR   "
#Remove leading and trailing spaces
print(customer.strip())
#Convert the name into title case
clean_name = customer.title()
#Print the clean name
print(clean_name)
#Print the name in uppercase
print(customer.upper())
#Print the name in lowercase
print(customer.lower())
print("===============================")

### Exerxise 3 
#Email Processing

email = "    GODSON.KUMI@GMAIL.COM  "

#1. Remove surrounding spaces
cleanEmail = email.strip()
print(cleanEmail)

#2. Convert the email to lowercase
print(cleanEmail.lower())

#3. Check whether it contains "@"
print( "@" in cleanEmail)

#4. Check whether it contains "gmail.com"
print("gmail.com" in cleanEmail.lower())

#5. Extract the username before @
domain = cleanEmail.split("@")
print(domain[0].lower())

#6 Extract the domain after @'
print(domain[-1].lower())

print("\n")

### EXERCISE 4 Phone Number cleaning
print("=====Exercise 4 Phone Number Cleaning====\n")
phone_number = "024-123-4567"
 #Produce 0241234567
 
split_number = phone_number.split("-")
#print(split_number)

new_number = split_number[0] + split_number[1] + split_number[2]

print(f"The clean number is: {new_number}\n")

print("====================================\n")
### Exercise 5 Sentence Processing


sentence = "python is an amazing programming language"

#1. Convert the sentence into title case
print(sentence.title())

#2. Count the characters
new_sentence = sentence.split()
combined_words = new_sentence[0]+new_sentence[1] +new_sentence[2]+new_sentence[3] +new_sentence[4]+ new_sentence[5]
print(combined_words)


print(len(combined_words))

#3. Count the number of words
print(len(new_sentence))
#4. Replace "amazing" with "powerful"
print(sentence.replace("amazing","powerful"))

#5. Split the sentences into individual words
print(new_sentence)
#6 Join the words using |
print(sentence.replace(" ", "|"))

#### MINI Project: Customer Information Formatter
firstName = input("Enter your first name: ").strip().title()
lastName = input("Enter your last name: ").strip().capitalize()
emailAddress = input("Enter your email address: ").strip().lower()
phoneNumber = input("Enter your phone number: ").strip()
city = input("Enter your city: ").strip().title()

fullName = firstName + " "+ lastName
emailSpliting = []
if "@" in emailAddress:
    emailSpliting = emailAddress.split("@")
else:
    print("Invalid Email Address")
    exit()

emailDomain = emailSpliting[-1]
emailUsername = emailSpliting[0]


usernameGenerator = firstName.replace(" ", "").lower()+"."+lastName.lower()
print("=" * 35)
print("\t\t CUSTOMER PROFILE ")
print("=" * 35)

print(f"Full Name: {fullName}")

print(f"Email Address: {emailAddress}")
print(f"Email Username: {emailUsername}")
print(f"Email Domain: {emailDomain}")
print(f"Phone Number: {phoneNumber}")
print(f"City: {city}\n")
print(f"Generated Username: \t---{usernameGenerator}---")
print("=" * 35)



## DAY 4
#### EXERCISE 1 Personal Information Collector

print(f" === Personal Information Collector === ")
firstName = input("Enter your first name: ").strip().title()
lastName = input("Enter your last name:").strip().title()
fullName = firstName + " " + lastName
age = int(input("Enter your age: "))
country = input("Enter your country: ").strip().title()
phoneNumber = input("Enter your Phone Number: ").strip().title()


print("=" * 35)
print(f"\t\t -- Personal Information -- ")
print("=" * 35)
print(f" Full Name: {fullName}")
print(f" Age: {age} ")
print(f"Country: {country}")
print(f"PhoneNumber: {phoneNumber}")
print("=" * 35)

#### EXERCISE 2 Calculator

firstNumber = int(input("Enter the first number: "))
secondNumber = int(input("Enter the second number: "))

addition = firstNumber + secondNumber
substraction = firstNumber - secondNumber
multiplication = firstNumber * secondNumber
division = firstNumber / secondNumber
floorDivision = firstNumber // secondNumber
remainder = firstNumber % secondNumber
exponential = firstNumber ** secondNumber

print("=" * 45)
print(f'\t --- Normal Arithmetic Calculator --- ')
print("=" * 45)
print(f"Addition: {addition}")
print(f"Substraction: {substraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")
print(f"Floor Division: {floorDivision}")
print(f"Remainder: {remainder}")
print(f"Exponentiation: {exponential}")
print("=" * 45)


### Exercise 3 Shopping Calculator


productName = input("Enter the name of the product: ").strip().title()
price = float(input("Enter the price of the product: "))
quantityBought = int(input("Enter the quantity of the product bought: "))
amountPaid = float(input("Enter the amount paid to the Saler: "))
remainingAmount = 0
totalCost = price * quantityBought
change = amountPaid - totalCost
amountSufficient = amountPaid >= totalCost
if not amountSufficient:
    remainingAmount = totalCost - amountPaid

print("=" * 35)
print(f"\t --- Receipt --- ")
print("=" * 35)
print(f"Product Name: {productName}")
print(f"Unit Price: Ghc {price}")
print(f"Quantity Bought: {quantityBought}")
print(f"Amount Paid: Ghc {amountPaid}")
print(f"Total Cost: Ghc {totalCost}")
print(f"Payment Sufficient: {amountSufficient}")
print(f"Change: Ghc {change}")
print(f"Remaining Amount: Ghc {remainingAmount}")

print("=" * 35)


### EXERCISE 4 EMPLOYEE SALARY BREAKDOWN

mployeeName = input("Enter employee name: ")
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

## Day 4 Mini-Project: Interactive Business Transaction System

import time

shopName = input("Enter shop name: ").strip().upper()
customerName = input("Enter customer name: ").strip().title()
productName = input("Enter product name: ").strip().title()
productPrice = float(input("Enter product price: "))
quantityBought = int(input("Enter quantity bought: "))
amountPaid = float(input("Enter amount paid: "))
telephoneNumber = input("Enter telephone number: ").strip()

subTotal = productPrice * quantityBought
change = amountPaid - subTotal
outStandingAmount = 0
paymentSufficient = amountPaid >= subTotal
if not paymentSufficient:
    outStandingAmount = subTotal - amountPaid

print("=" * 35)
print(f" {shopName} RETAIL STORE ")
print(f" \tCUSTOMER RECEIPT")
print(F"RS04235")
print("=" * 35)
print(f"Customer Name: {customerName}")
print(f"Telephone Number: {telephoneNumber}")
print(f"Product Name: {productName}")
print(f"Unit Price: Ghc {productPrice:.2f}")
print(f"Quantity Bought: {quantityBought}")
print("-" * 35)
print(f"Subtotal: Ghc {subTotal:,.2f}")
print(f"Amount Paid: GHc {amountPaid:,.2f}")
print(f"Change: Ghc {change:,.2f}")
print(f"Outstanding Amount: Ghc {outStandingAmount:,.2f}")
print(f"Payment Sufficient: {paymentSufficient}")
print("=" * 35)
print(f"Time {time.asctime()}")
print(f"\t\t\tThank You !!!")
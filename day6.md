#Exercise 1
for i in range(1,21):
    print(i, end=",")



#Exercise 2
for num in range(1,51):
    if num % 2 == 0:
        print(f"This is an even number: {num}")

# #Exercise 3
num = 10
while num > 0:
    print(f"Timer Count Down {num}")
    num-=1
    # sleep(1.5)
print(f"Happy New Year!")


# #Exercise 4 Multiplication table
number = int(input("Enter your number: "))

for num in range(1,13):
    print(f"{number} * {num} = {num * number}")


# # Exercise 5 finding the sum and average of five numbers entered
total_sum = 0
for num in range(5):
    number = int(input(f"Enter your number: "))
    total_sum+= number
average = total_sum / 5
print(F"The sum is: {total_sum}\nThe average is {average}")


# #Exercise 6 password login
password = "ghana2026"

i = 3
while i > 0:
    password_attempt = input("Please enter your password: ").strip().lower()
    if password_attempt != password:
        print(f"Access Denied: Your password is incorrect.")
    else:
        print("Access Granted")
        break
    i -=1
    if i < 1:
        print("Too many incorrect password attempts")
# print(f"You have exhausted your attempt {i} times, try again later!!!")


#Exercise 7 vowel count

vowel = "aeiou"
vowel_counter = 0

sentence = input("Type your sentence: ").strip().lower()

for char in sentence:
    if char in vowel:
        vowel_counter += 1
print(f"The number if vowels are {vowel_counter}")


#Exercise 8

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
total_sales = 0
highest_sale = 0

sales_list = []
for day in days:
    sales = float(input(f"Enter the sales for {day}: "))
    sales_list.append(sales)
    total_sales += sales
    if  sales > highest_sale:
        highest_sale = sales

lowest_sale = sales_list[0]
for sale in sales_list:
    if sale < lowest_sale:
        lowest_sale = sale

average_sales = total_sales / len(days)
print(f"Total week sales: {total_sales}")
print(f"Average sales: {average_sales}")
print(f"Highest sale: {highest_sale}")
print(f"Lowest sale: {lowest_sale}")



# Day 6 mini project

shop_name = input("Enter the name of the shop: ").strip().upper()
if not shop_name:
    print("Please enter a valid shop name.")
    exit()

number_of_transaction = int(input("Enter the number of transactions records: "))

items = 0
total_sales = 0
counter_for_500 = 0
# highest_transaction = 0
transactions_list = []
while items < number_of_transaction:
    transaction = float(input("Enter the the transaction: "))
    if transaction < 0:
        print("Please enter a valid transaction number.")
        exit()

    transactions_list.append(transaction)

    if transaction >= 500:
        counter_for_500 += 1
    total_sales += transaction
    
    items += 1
    
average_sale = total_sales / number_of_transaction

highest_transaction = transactions_list[0]
lowest_transaction = transactions_list[0]

for high_items in transactions_list:
    if high_items > highest_transaction:
        highest_transaction = high_items

for low_item in transactions_list:
    if low_item < lowest_transaction:
        lowest_transaction = low_item

print("=" *15 + f" {shop_name} RETAIL "+ "=" *15)
print(f"Transaction Recorded: {number_of_transaction}\n")
print(f"Total sales: Ghc {total_sales:,.2f}")
print(f"Average sales: Ghc {average_sale:,.2f}")
print(f"Largest sales: Ghc {highest_transaction:,.2f}")
print(f"Smallest sales: Ghc {lowest_transaction:,.2f}\n")
print(f"Transactions > Ghc 500: {counter_for_500}")
print("=" * 35)
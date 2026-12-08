# Day 6 mini project

shop_name = input("Enter the name of the shop: ").strip().upper()
if not shop_name:
    print("Please enter a valid shop name.")
    exit()

number_of_transaction = int(input("Enter the number of transactions records: "))
if number_of_transaction < 0:
    print("Please enter a valid transaction number.")
    exit()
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
print(f"Transactions >= Ghc 500: {counter_for_500}")
print("=" * 35)
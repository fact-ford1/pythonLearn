# Smart Retail Checkout system

# accepting the shop name
shop_name = input("Enter the name of the shop: ").strip().upper()


# accepting customer's name
customer_name = input("Enter customer name: ").strip().title()


#taking number of product being bought
number_of_product = int(input("Enter the number of product: "))
if number_of_product <= 0:
    print("Invalid Number of Product!!!")
    exit()

#declaring of some variables
change = 0.0
outstanding = 0.0
counter = 1
product_list = []
unit_price_list = []
quantity_bought_list = []
subtotal = 0
grand_total = 0
while counter <= number_of_product:
    product_name = input("Enter the name of the product: ").strip().title()
    if not product_name:
        print("Invalid Product Name!!!")
        exit()
    else:
        product_list.append(product_name)

    unit_price = float(input("Enter the price of the product: "))
    if unit_price <= 0:
        print("Invalid Unit Price!!!")
        exit()
    else:
        unit_price_list.append(unit_price)

    quantity_bought = int(input("Enter the quantity bought: "))
    if quantity_bought <= 0:
        print(f"Invalid Quantity Bought!!!")
        exit()
    else:
        quantity_bought_list.append(quantity_bought)
    counter += 1

# accepting amount to be paid
amount_paid = float(input("Enter the amount paid: "))
if amount_paid < 0:
    print("Invalid Amount Paid!!!")
    exit()

#accepting payment method
payment_mode = input("Mode of payment ['Mobile Money', 'Cash', 'Card']: ").strip().title()
payment_method = ["Mobile Money", "Card", "Cash"]
if not payment_mode in payment_method:
    print("Invalid Payment Mode!!!")
    exit()


print("=" * 40)
print(f"\t {shop_name} RETAIL STORE ")
print("\t\t CUSTOMER RECEIPT")
print("=" * 40)
print(f"Customer Name: {customer_name}")
print("-" * 40)
for i in range(number_of_product):
    # print(f"1. {subtotal:,.2f}")
    subtotal = unit_price_list[i] * quantity_bought_list[i]

    print(f"Product: {product_list[i]}")
    print(f"Unit Price: GH₵{unit_price_list[i]:.2f}")
    print(f"Quantity: {quantity_bought_list[i]}")
    print(f"Subtotal: GH₵{subtotal:.2f}")
    print("-" * 40)
    grand_total += subtotal
    # print(f"2. {subtotal}")



# assigning discount
if grand_total >= 1000:
    discount_percent = 10
    message = "Qualified for a discount"
elif grand_total >= 500:
    discount_percent = 5
    message = "Qualified for a discount"
else:
    discount_percent = 0
    message = "Sorry You did not qualify a discount"


#Discount amount
discount_amount = grand_total * (discount_percent/100)

#calculating the payable amount when the discount amount has deducted from subtotal
payable_amount = grand_total - discount_amount


# checking payment sufficiency
if amount_paid >= payable_amount:
    payment_status = "Paid"
    change = amount_paid - payable_amount
else:
    payment_status = "Outstanding"
    outstanding = payable_amount - amount_paid


print("*" * 40)
print(f"Total before discount:  Ghc {grand_total:,.2f}")
print(f"Discount Status  : {message}")
print(f"Discount percent: {discount_percent}%")
print(f"Discount amount: Ghc {discount_amount:,.2f}")
print(f"Amount Paid: Ghc {amount_paid:,.2f}")
print(f"Total amount after discount: Ghc {payable_amount:,.2f}")
print(f"Change: Ghc {change:,.2f}")
print(f"Outstanding: Ghc {outstanding:,.2f}")
print(f"Payment mode: {payment_mode}")
print(f"Payment Status: {payment_status}")

print("=" * 40)
print(f"\t\t Thank You For Shopping at {shop_name} RETAIL VENTURES")
print("=" * 40)

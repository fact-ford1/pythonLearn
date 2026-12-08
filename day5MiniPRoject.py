# Smart Retail Checkout system

shop_name = input("Enter the name of the shop: ").strip().upper()

customer_name = input("Enter customer name: ").strip().title()

number_of_product = int(input("Enter the number of product: "))

change = 0
outstanding = 0
product_list = []

if number_of_product <= 0:
    print("Invalid Number of Product!!!")
    exit()
elif number_of_product == 1:
    product_name = input("Enter the name of the product: ").strip().title()
else:
    product_name = input("Enter the name of the product or products: ").strip().title()
    if " " in product_name:
        product_list = product_name.split(" ")
    elif "," in product_name:
        product_list = product_name.split(",")
    else:
        product_list = []

# special_character = [" ", ","]
# for char in special_character:
#     while char in product_name:
#     if char in product_name:
#         product_list = product_name.split()
#     else:
#     pass

if number_of_product == 1:
    unit_price = float(input("Enter the price of the product: "))
    if unit_price <= 0:
        print(f"Invalid Unit Price!!!")
        exit()
    else:
        pass
    quantity_bought = int(input("Enter the quantity bought: "))
    total_amount = quantity_bought * unit_price

    # accepting the amount
    amount_paid = float(input("Enter the amount paid: "))
    if amount_paid < 0:
        print("Invalid Amount Paid!!!")
        exit()
    else:
        pass
    payment_mode = input("Mode of payment ['Mobile Money', 'Cash', 'Card']: ").strip().title()
    payment_method = ["Mobile Money", "Card", "Cash"]
    if payment_mode in payment_method:
        pass
    else:
        print("Invalid Payment Mode!!!")
        exit()


    if total_amount >= 1000:
        discount_percent = 10
        message = "Qualified for a discount"
    elif 500 <= total_amount <= 999.9:
        discount_percent = 5
        message = "Qualified for a discount"
    else:
        discount_percent = 0
        message = "Sorry You did not qualify a discount"

    discount_amount = total_amount * (discount_percent / 100)
    payable_amount = total_amount - discount_amount

    # checking for payment sufficiency

    if amount_paid >= payable_amount:
        payment_status = "Paid"
        change = amount_paid - payable_amount
    else:
        payment_status = "Outstanding"
        outstanding = payable_amount - amount_paid

    print("=" * 40)
    print(f"\t {shop_name} RETAIL STORE ")
    print("\t\t CUSTOMER RECEIPT")
    print("=" * 40)
    print(f"Customer Name: {customer_name}")
    print(f"Product Name: {product_name}")
    print(f"Unit Price: {unit_price}")
    print(f"Quantity bought: {quantity_bought}")
    print("*" * 40)
    print(f"Subtotal:  Ghc {total_amount:,.2f}")
    print(f"Discount Status  : {message}")
    print(f"Discount percent: {discount_percent}%")
    print(f"Discount amount: Ghc {discount_amount:,.2f}")
    print(f"Amount Paid: Ghc {amount_paid:,.2f}")
    print(f"Payable amount: Ghc {payable_amount:,.2f}")
    print(f"Change: Ghc {change:,.2f}")
    print(f"Outstanding: Ghc {outstanding:,.2f}")
    print(f"Payment mode: {payment_mode}")
    print(f"Payment Status: {payment_status}")


else:
    unit_price = input("Enter the prices of the product[separate them with ',']: ").strip()
    if " " in unit_price:
        unit_price_list = unit_price.split(" ")
    elif "," in unit_price:
        unit_price_list = unit_price.split(",")
    else:
        unit_price_list = []


    price_list_float = [float(price) for price in unit_price_list]


    #Matching prices number and number of product
    if len(unit_price_list) == number_of_product:
        pass
    else:
        print("The product prices and the number of product DO NOT MATCH!!!")
        exit()
    for price in unit_price_list:
        if float(price) <= 0:
            print("Invalid Unit Price!!!")
            exit()
        else:
            pass
# while len(product_list) != 0:
#     price_list = unit_price.split(" ")


    # Taking the quantity of products bought
    quantity_bought = input("Enter the quantity of products bought [separate them with ',']: ").strip()
    quantity_bought_list = quantity_bought.split(",")
    if len(quantity_bought_list) == number_of_product:
        # finding the total by iterating through and multiplying the quantities and the unit price
        total_amount = 0
        quantity_bought_float = [int(quantity) for quantity in quantity_bought_list]
        for iteration, quantity in quantity_bought_float,price_list_float:
            if iteration <= 0:
                print("Invalid Quantity!!!")
                exit()
            else:
                    total_amount += float(quantity) * float(iteration)
        # accepting the amount and the mode of payment
        amount_paid = float(input("Enter the amount paid: "))
        if amount_paid < 0:
            print("Invalid Amount Paid!!!")
            exit()
        else:

            if total_amount >= 3000:
                discount_percent = 15
                message = "Qualified for a discount"
            elif 1000 <= total_amount <= 2999.9:
                discount_percent = 10
                message = "Qualified for a discount"
            elif 500 <= total_amount <=999.9:
                discount_percent = 5
                message = "Qualified for a discount"
            else:
                discount_percent = 0
                message = "Sorry you did not qualify for a discount"

            payment_mode = input("Mode of payment ['Mobile Money', 'Cash', 'Card']: ").strip().title()
            payment_method = ["Mobile Money", "Card", "Cash"]

            if payment_mode in payment_method:
                pass
            else:
                print("Invalid Payment Mode!!!")
                exit()

            discount_amount = total_amount * (discount_percent / 100)
            payable_amount = total_amount - discount_amount

            # checking for payment sufficiency

            if amount_paid >= payable_amount:
                payment_status = "Paid"
                change = amount_paid - payable_amount
            else:
                payment_status = "Outstanding"
                outstanding = payable_amount - amount_paid

            print("=" * 40)
            print(f"\t {shop_name} RETAIL STORE ")
            print("\t\t CUSTOMER RECEIPT")
            print("=" * 40)
            print(f"Customer Name: {customer_name}")
            print(f"Product Name: {product_list}")
            print(f"Unit Price: {unit_price}")
            print(f"Quantity bought: {quantity_bought}")
            print("*" * 40)
            print(f"Subtotal:  Ghc {total_amount:,.2f}")
            print(f"Discount Status  : {message}")
            print(f"Discount percent: {discount_percent}%")
            print(f"Discount amount: Ghc {discount_amount:,.2f}")
            print(f"Amount Paid: Ghc {amount_paid:,.2f}")
            print(f"Payable amount: Ghc {payable_amount:,.2f}")
            print(f"Change: Ghc {change:,.2f}")
            print(f"Outstanding: Ghc {outstanding:,.2f}")
            print(f"Payment mode: {payment_mode}")
            print(f"Payment Status: {payment_status}")

    else:
        print("The quantity of products bought DO NOT MATCH!!!")
        exit()






# if quantity_bought <= 0:
#     print(f"Invalid Purchased Quantity!!!")
#     exit()
# else:
#     pass

# amount_paid = float(input("Enter the amount paid"))
# if amount_paid < 0:
#     print("Invalid Amount Paid!!!")
#     exit()
# else:
#     pass
# payment_mode = input("Mode of payment ['Mobile Money', 'Cash', 'Card']").strip().title()
# payment_method = ["Mobile Money", "Card", "Cash"]
# if payment_mode in payment_method:
#     pass
# else:
#     print("Invalid Payment Mode!!!")
#     exit()
#
# subtotal = quantity_bought * unit_price
#
# if amount_paid <= subtotal:
#     payment_status = "Paid"
#     change = amount_paid - subtotal
# else:
#     payment_status = "Outstanding"
#     outstanding = subtotal - amount_paid
#
# if subtotal >= 1000:
#     discount_percent = 10
# elif 500 <= subtotal <= 999.9:
#     discount_percent = 5
# else:
#     discount_percent = 0

print("=" * 40)
print(f"\t\t Thank You For Shopping at {shop_name} RETAIL VENTURES")
print("=" * 40)
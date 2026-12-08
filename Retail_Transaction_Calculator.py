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
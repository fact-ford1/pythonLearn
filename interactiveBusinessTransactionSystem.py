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
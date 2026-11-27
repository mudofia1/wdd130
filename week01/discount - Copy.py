DISCOUNT_RATE=.1
TAX_RATE=.6
subtotal=float(input("Enter the subtotal: "))
tax=subtotal*TAX_RATE
total=subtotal+tax
print(f"subtotal{subtotal}")
print(f"TAX{tax}")
print(f"Total Due{total}")
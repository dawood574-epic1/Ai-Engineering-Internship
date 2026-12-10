price1 = float(input("Enter the price of product 1: "))
price2 = float(input("Enter the price of product 2: "))
price3 = float(input("Enter the price of product 3: "))

Total = price1 + price2 + price3
average = Total / 3

print(f"Total bill: {Total:.2f}")
print(f"Average price: {average:.2f}")

name = input("Enter a name: ")

if name.startswith(("S", "s")):
    print("The name starts with S.")
else:
    print("The name does not start with S.")

user_name = input("enter your name: ")
print("\nHello,", user_name)
print("welcome to customer business inventory")
name = input("enter customer name: ")
items = int(input("enter number of items: "))
price = float(input("enter price of one item: "))
total = items * price

print("\n---results---")
print("customer:", name)
print("items:", items)
print("price:", price)
print("total cost:",total)


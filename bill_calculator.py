# Simple Bill Calculator: asks for a price and a quantity, then shows the total

# input() always returns a string, so convert price to a float and quantity to an int
price = float(input("Enter the price of one item: "))
quantity = int(input("How many items do you want? "))

# Calculate the total
total = price * quantity

# Show a friendly summary using an f-string (:.2f gives two decimal places)
print(f"{quantity} items at {price:.2f} each = {total:.2f}")
print("Thank you for shopping with us!")

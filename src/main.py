amount = float(input("Enter purchase amount: "))
membership = int(input("Enter membership (1-Regular, 2-Premium, 3-Gold): "))
quantity = int(input("Enter number of products: "))
payment = int(input("Enter payment method (1-Cash, 2-Card, 3-UPI): "))

if amount <= 0:
    print("Invalid purchase amount")

elif quantity <= 0:
    print("Invalid product quantity")

elif membership < 1 or membership > 3:
    print("Invalid membership type")

elif payment < 1 or payment > 3:
    print("Invalid payment method")

else:

    # Purchase discount
    if amount < 1000:
        discount = 0

    elif amount < 5000:
        discount = 5

    elif amount < 10000:
        discount = 10

    else:
        discount = 15

    # Membership discount
    if membership == 1:
        membership_discount = 0

    elif membership == 2:
        membership_discount = 5

    else:
        membership_discount = 10

    discount += membership_discount

    # Product quantity discount
    if quantity > 5:
        discount += 2

    # Payment discount
    if payment == 3:
        discount += 3

    # Maximum discount limit
    if discount > 30:
        discount = 30

    discount_amount = amount * discount / 100

    final_amount = amount - discount_amount

    print("Purchase amount:", amount)
    print("Total discount:", discount, "%")
    print("Discount amount:", discount_amount)
    print("Final payable amount:", final_amount)

print()

# Level 2: Advanced Logic

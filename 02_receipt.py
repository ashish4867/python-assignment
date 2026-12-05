item_name=input("Enter the item name: ")
item_price=float(input("Enter the item price: "))   
item_quantity=int(input("Enter the item quantity: "))

sub_total=item_price*item_quantity
with_vat=sub_total*1.13  # adding 13% VAT

print("\nReceipt")
print(f"Item: {item_name}")
print(f"Price: Rs {item_price:.2f}")
print(f"Quantity: {item_quantity}")
print(f"Subtotal: Rs {sub_total:.2f}")
print(f"Total (with VAT): Rs {with_vat:.2f}")

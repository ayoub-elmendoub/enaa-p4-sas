# Ticket de caisse

item = input("Article : ")
price = float(input("Prix : "))
quantity = int(input("Quantité : "))
discount_p = float(input("Remise en % : "))

print(f"{quantity} X {item}")

total = quantity * price
discount = total * discount_p / 100

print(f"Total   :  {total:.2f} DH")
print(f"Remise  :  {discount:.2f} DH")
print(f"À payer :  {(total - discount):.2f} DH")

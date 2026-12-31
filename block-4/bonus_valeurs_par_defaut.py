# Default values

def calcul_total(price, discount=0, delivery_fee=5):
  discount_amount = price * (discount / 100)
  total = price - discount_amount + delivery_fee
  return total


print(f"Total (100 DH, défaut) : {calcul_total(100)} DH")
print(f"Total (100 DH, 10% remise) : {calcul_total(100, 10)} DH")
print(f"Total (200 DH, livraison gratuite) : {calcul_total(200, delivery_fee=0)} DH")

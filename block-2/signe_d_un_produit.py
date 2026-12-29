# Signe d’un produit

first_number = float(input("Premier nombre : "))
second_number = float(input("Deuxième nombre : "))

if first_number == 0 or second_number == 0:
  print("Produit nul")
elif (first_number > 0 and second_number > 0) or (first_number < 0 and second_number < 0):
  print("Produit positif")
else:
  print("Produit négatif")

# Christmas tree

height = int(input("Hauteur : "))

if height <= 0:
  print("La hauteur doit être supérieure à 0.")
else:
  spaces = height - 1
  stars = 1
  row = 0

  while row < height:
    print(" " * spaces + "*" * stars)
    spaces -= 1
    stars += 2
    row += 1
